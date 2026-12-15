"""Split the active design's solid bodies into Fusion's four body types.

Makes four components side by side along +X, each holding a copy:
  1-solid    solid bodies (blue in the browser)
  2-surface  the same shape as surface bodies (Unstitch)
  3-form     a rough T-spline version: one smooth form block per body, sized
             to its bounding box (the API cannot convert a solid exactly)
  4-mesh     triangle mesh bodies
The original bodies are not changed. Run through the Fusion MCP, or as a
script (Shift+S > Scripts > + > this file's folder > Run).
"""

import traceback

import adsk.core
import adsk.fusion

GAP_CM = 3.0  # 30 mm between the versions
COLOR = True  # paint each version in its body type's colour
LABELS = True  # write the type name on the ground in front of each version

# Body-type colours, as in Fusion's browser icons
COLORS = {
    '1-solid': ('f2b solid blue', (120, 175, 235)),
    '2-surface': ('f2b surface orange', (245, 180, 130)),
    '3-form': ('f2b form purple', (170, 120, 220)),
    '4-mesh': ('f2b mesh gold', (225, 185, 60)),
}


def _source_bodies(root):
    bodies = [b for b in root.bRepBodies if b.isSolid and b.isVisible]
    for occ in root.allOccurrences:
        bodies += [b for b in occ.bRepBodies if b.isSolid and b.isVisible]
    return bodies


def _bbox(bodies):
    box = None
    for b in bodies:
        if box is None:
            box = b.boundingBox.copy()
        else:
            box.combine(b.boundingBox)
    return box


def _new_component(root, name, dx_cm):
    m = adsk.core.Matrix3D.create()
    m.translation = adsk.core.Vector3D.create(dx_cm, 0, 0)
    occ = root.occurrences.addNewComponent(m)
    occ.component.name = name
    return occ


def _add_copies(comp, temp_bodies, is_parametric):
    base = None
    if is_parametric:
        base = comp.features.baseFeatures.add()
        base.startEdit()
    added = [comp.bRepBodies.add(tb, base) if base else comp.bRepBodies.add(tb)
             for tb in temp_bodies]
    if base:
        base.finishEdit()
        added = [b for b in comp.bRepBodies]
    return added


def _appearance(app, design, name, rgb):
    """A plain glossy plastic in the given colour, kept in the design."""
    a = design.appearances.itemByName(name)
    if a:
        return a
    lib = app.materialLibraries.itemByName('Fusion Appearance Library')
    a = design.appearances.addByCopy(lib.appearances.itemByName('Plastic - Glossy (White)'), name)
    for i in range(a.appearanceProperties.count):
        cp = adsk.core.ColorProperty.cast(a.appearanceProperties.item(i))
        if cp and cp.id in ('opaque_albedo', 'generic_diffuse', 'diffuse'):
            cp.value = adsk.core.Color.create(rgb[0], rgb[1], rgb[2], 255)
    return a


def _paint(app, design, occ):
    name, rgb = COLORS[occ.component.name]
    a = _appearance(app, design, name, rgb)
    for b in occ.component.bRepBodies:
        b.appearance = a
    for m in occ.component.meshBodies:
        m.appearance = a  # shows once mesh face groups are switched off


def _labels(root, src_box, step):
    """Sketch text on the ground in front of each version."""
    names = ['ORIGINAL', 'SOLID', 'SURFACE', 'FORM (rough)', 'MESH']
    cx0 = (src_box.minPoint.x + src_box.maxPoint.x) / 2
    y = src_box.minPoint.y - 2.0
    sk = root.sketches.add(root.xYConstructionPlane)
    sk.name = 'body type labels'
    for i, text in enumerate(names):
        cx = cx0 + step * i
        inp = sk.sketchTexts.createInput2(text, 1.5)
        inp.setAsMultiLine(adsk.core.Point3D.create(cx - 7, y - 3, 0),
                           adsk.core.Point3D.create(cx + 7, y, 0),
                           adsk.core.HorizontalAlignments.CenterHorizontalAlignment,
                           adsk.core.VerticalAlignments.MiddleVerticalAlignment, 0)
        sk.sketchTexts.add(inp)


def run(context=None):
    app = adsk.core.Application.get()
    ui = app.userInterface
    try:
        design = adsk.fusion.Design.cast(app.activeProduct)
        if design is None:  # activeProduct can be empty when run through the MCP
            design = adsk.fusion.Design.cast(
                app.activeDocument.products.itemByProductType('DesignProductType'))
        root = design.rootComponent
        is_param = design.designType == adsk.fusion.DesignTypes.ParametricDesignType
        src = _source_bodies(root)
        if not src:
            raise RuntimeError('No visible solid bodies in this design.')
        tmp = adsk.fusion.TemporaryBRepManager.get()
        box = _bbox(src)
        width = box.maxPoint.x - box.minPoint.x
        step = width + GAP_CM
        report = []

        # 1-solid
        solid = _new_component(root, '1-solid', step * 1)
        _add_copies(solid.component, [tmp.copy(b) for b in src], is_param)
        report.append('1-solid: %d solid bodies' % solid.component.bRepBodies.count)

        # 2-surface: copy, then unstitch every face into surface bodies
        surf = _new_component(root, '2-surface', step * 2)
        copies = _add_copies(surf.component, [tmp.copy(b) for b in src], is_param)
        targets = adsk.core.ObjectCollection.create()
        for b in copies:
            targets.add(b)
        surf.component.features.unstitchFeatures.add(targets, False)
        n_surf = sum(1 for b in surf.component.bRepBodies if not b.isSolid)
        report.append('2-surface: %d surface bodies' % n_surf)

        # 3-form: the API can't convert a solid to T-splines, so build a rough
        # sculpt: one T-spline box per body, sized to its bounding box
        form = _new_component(root, '3-form', step * 3)
        ff = form.component.features.formFeatures.add()
        ff.startEdit()
        xd = adsk.core.Vector3D.create(1, 0, 0)
        yd = adsk.core.Vector3D.create(0, 1, 0)
        for b in src:
            bb = b.boundingBox
            sx = max(bb.maxPoint.x - bb.minPoint.x, 0.05)
            sy = max(bb.maxPoint.y - bb.minPoint.y, 0.05)
            sz = max(bb.maxPoint.z - bb.minPoint.z, 0.05)
            big = max(sx, sy, sz)
            inp = ff.tSplineBodies.createBoxInput(bb.minPoint.copy(), xd, yd, sx, sy, sz)
            inp.xFaceCount = 2 if sx > big / 2 else 1
            inp.yFaceCount = 2 if sy > big / 2 else 1
            inp.zFaceCount = 2 if sz > big / 2 else 1
            ff.tSplineBodies.addByShapeInput(inp)
        ff.finishEdit()
        ff.timelineObject.name = 'form: sculpt blocks'
        report.append('3-form: %d rough T-spline bodies (sculpt further by hand)'
                      % form.component.bRepBodies.count)

        # 4-mesh: tessellate each body and add it as a mesh body
        mesh = _new_component(root, '4-mesh', step * 4)
        mcomp = mesh.component
        base = None
        if is_param:
            base = mcomp.features.baseFeatures.add()
            base.startEdit()
        for b in src:
            calc = b.meshManager.createMeshCalculator()
            calc.setQuality(adsk.fusion.TriangleMeshQualityOptions.HighQualityTriangleMesh)
            tm = calc.calculate()
            mcomp.meshBodies.addByTriangleMeshData(
                tm.nodeCoordinatesAsDouble, tm.nodeIndices,
                tm.normalVectorsAsDouble, tm.nodeIndices)
        if base:
            base.finishEdit()
        report.append('4-mesh: %d mesh bodies' % mcomp.meshBodies.count)

        if COLOR:
            for occ in (solid, surf, form, mesh):
                _paint(app, design, occ)
            report.append('colours: solid blue, surface orange, form purple, mesh gold')
        if LABELS:
            _labels(root, box, step)

        msg = 'Split done, originals unchanged:\n' + '\n'.join(report)
        print(msg)
        if context is not None:
            ui.messageBox(msg)
        return msg
    except Exception:
        err = traceback.format_exc()
        print(err)
        if context is not None:
            ui.messageBox('Split failed:\n' + err)
        return err


def stop(context):
    pass

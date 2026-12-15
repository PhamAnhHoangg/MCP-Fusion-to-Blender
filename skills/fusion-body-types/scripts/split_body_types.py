"""Split the active design's solid bodies into Fusion's four body types.

Makes four components side by side along +X, each holding a copy:
  1-solid    solid bodies (blue in the browser)
  2-surface  the same shape as surface bodies (Unstitch)
  3-form     empty, with steps to convert to T-spline by hand (no API for it)
  4-mesh     triangle mesh bodies
The original bodies are not changed. Run through the Fusion MCP, or as a
script (Shift+S > Scripts > + > this file's folder > Run).
"""

import traceback

import adsk.core
import adsk.fusion

GAP_CM = 3.0  # 30 mm between the versions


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

        # 3-form: placeholder, T-splines can't be made from a solid by the API
        form = _new_component(root, '3-form', step * 3)
        report.append('3-form: empty, convert by hand (see the skill)')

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

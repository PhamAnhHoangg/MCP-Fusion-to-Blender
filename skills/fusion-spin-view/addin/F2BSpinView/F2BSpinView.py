"""F2B Spin View: spins the Fusion view like a turntable until the user clicks.

Install once: Utilities > Add-ins (Shift+S) > Add-ins tab > + > pick this
F2BSpinView folder > Run (tick "Run on Startup" to keep it). It adds a
"Spin View" button under Utilities > Add-ins. Claude can start it with
    app.userInterface.commandDefinitions.itemById('F2BSpinView').execute()

While it spins, a click in the canvas, Esc, or Cancel stops it.
"""

import math
import threading
import traceback

import adsk.core

CMD_ID = 'F2BSpinView'
EVENT_ID = 'F2BSpinViewTick'
PANEL_ID = 'SolidScriptsAddinsPanel'
TICK_SECONDS = 0.03  # about 33 frames per second

_app = None
_ui = None
_handlers = []          # keep event handlers alive
_tick_event = None
_stop = threading.Event()
_thread = None
_state = {'deg_per_tick': 1.2, 'direction': -1.0}


def _up_axis():
    """World up for the turntable: Z for Z-up designs, Y for Y-up ones."""
    try:
        orient = _app.preferences.generalPreferences.defaultModelingOrientation
        if orient == adsk.core.DefaultModelingOrientations.YUpModelingOrientation:
            return adsk.core.Vector3D.create(0, 1, 0)
    except Exception:
        pass
    return adsk.core.Vector3D.create(0, 0, 1)


def _spin_once():
    vp = _app.activeViewport
    if vp is None:
        return
    cam = vp.camera
    angle = math.radians(_state['deg_per_tick']) * _state['direction']
    rot = adsk.core.Matrix3D.create()
    rot.setToRotation(angle, _up_axis(), cam.target)
    eye = cam.eye
    eye.transformBy(rot)
    up = cam.upVector
    up.transformBy(rot)
    cam.eye = eye
    cam.upVector = up
    cam.isSmoothTransition = False
    vp.camera = cam
    vp.refresh()


def _stop_spinning():
    global _thread
    _stop.set()
    if _thread is not None and _thread is not threading.current_thread():
        _thread.join(timeout=1.0)
    _thread = None


def _ticker():
    while not _stop.is_set():
        _app.fireCustomEvent(EVENT_ID, '')
        _stop.wait(TICK_SECONDS)


def _start_spinning():
    global _thread
    _stop_spinning()
    _stop.clear()
    _thread = threading.Thread(target=_ticker, daemon=True)
    _thread.start()


class TickHandler(adsk.core.CustomEventHandler):
    def notify(self, args):
        if _stop.is_set():
            return
        try:
            _spin_once()
        except Exception:
            _stop.set()
            if _ui:
                _ui.messageBox('Spin View stopped:\n' + traceback.format_exc())


class ClickHandler(adsk.core.MouseEventHandler):
    def notify(self, args):
        _stop_spinning()
        try:
            args.firingEvent.sender.doExecute(True)  # end the command
        except Exception:
            pass


class InputChangedHandler(adsk.core.InputChangedEventHandler):
    def notify(self, args):
        inp = args.input
        if inp.id == 'speed':
            # degrees per second -> degrees per tick
            _state['deg_per_tick'] = inp.valueOne * TICK_SECONDS
        elif inp.id == 'direction':
            name = inp.selectedItem.name if inp.selectedItem else ''
            _state['direction'] = -1.0 if name.startswith('Left') else 1.0


class DestroyHandler(adsk.core.CommandEventHandler):
    def notify(self, args):
        _stop_spinning()


class CreatedHandler(adsk.core.CommandCreatedEventHandler):
    def notify(self, args):
        try:
            cmd = args.command
            cmd.isOKButtonVisible = False
            cmd.cancelButtonText = 'Stop'
            inputs = cmd.commandInputs
            inputs.addTextBoxCommandInput(
                'help', '', 'Spinning. Click in the view or press Esc to stop.', 2, True)
            speed = inputs.addIntegerSliderCommandInput('speed', 'Degrees per second', 5, 120)
            speed.valueOne = int(round(_state['deg_per_tick'] / TICK_SECONDS))
            direction = inputs.addDropDownCommandInput(
                'direction', 'Direction', adsk.core.DropDownStyles.TextListDropDownStyle)
            direction.listItems.add('Left to right', _state['direction'] < 0)
            direction.listItems.add('Right to left', _state['direction'] > 0)

            for event, handler in (
                    (cmd.mouseClick, ClickHandler()),
                    (cmd.mouseDown, ClickHandler()),
                    (cmd.inputChanged, InputChangedHandler()),
                    (cmd.destroy, DestroyHandler())):
                event.add(handler)
                _handlers.append(handler)
            _start_spinning()
        except Exception:
            if _ui:
                _ui.messageBox('Spin View failed:\n' + traceback.format_exc())


def run(context):
    global _app, _ui, _tick_event
    try:
        _app = adsk.core.Application.get()
        _ui = _app.userInterface

        _tick_event = _app.registerCustomEvent(EVENT_ID)
        tick = TickHandler()
        _tick_event.add(tick)
        _handlers.append(tick)

        cmd_def = _ui.commandDefinitions.itemById(CMD_ID)
        if cmd_def is None:
            cmd_def = _ui.commandDefinitions.addButtonDefinition(
                CMD_ID, 'Spin View',
                'Spin the model left to right like a turntable until you click.')
        created = CreatedHandler()
        cmd_def.commandCreated.add(created)
        _handlers.append(created)

        panel = _ui.allToolbarPanels.itemById(PANEL_ID)
        if panel and panel.controls.itemById(CMD_ID) is None:
            panel.controls.addCommand(cmd_def)
    except Exception:
        if _ui:
            _ui.messageBox('Spin View add-in failed to start:\n' + traceback.format_exc())


def stop(context):
    try:
        _stop_spinning()
        panel = _ui.allToolbarPanels.itemById(PANEL_ID)
        if panel:
            ctrl = panel.controls.itemById(CMD_ID)
            if ctrl:
                ctrl.deleteMe()
        cmd_def = _ui.commandDefinitions.itemById(CMD_ID)
        if cmd_def:
            cmd_def.deleteMe()
        if _tick_event:
            _app.unregisterCustomEvent(EVENT_ID)
        _handlers.clear()
    except Exception:
        if _ui:
            _ui.messageBox('Spin View add-in failed to stop:\n' + traceback.format_exc())

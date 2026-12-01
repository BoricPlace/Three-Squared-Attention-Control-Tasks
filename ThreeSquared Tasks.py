#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2026.2.5),
    on November 30, 2026, at 23:53
If you publish work using this script the most relevant publication is:

    Peirce J, Gray JR, Simpson S, MacAskill M, Höchenberger R, Sogo H, Kastman E, Lindeløv JK. (2019) 
        PsychoPy2: Experiments in behavior made easy Behav Res 51: 195. 
        https://doi.org/10.3758/s13428-018-01193-y

"""

# --- Import packages ---
from psychopy import locale_setup
from psychopy import prefs
from psychopy import plugins
plugins.activatePlugins()
from psychopy import sound, gui, visual, core, data, event, logging, clock, colors, layout, hardware
from psychopy.tools import environmenttools
from psychopy.constants import (
    NOT_STARTED, STARTED, PLAYING, PAUSED, STOPPED, STOPPING, FINISHED, PRESSED, 
    RELEASED, FOREVER, priority
)

import numpy as np  # whole numpy lib is available, prepend 'np.'
from numpy import (sin, cos, tan, log, log10, pi, average,
                   sqrt, std, deg2rad, rad2deg, linspace, asarray)
from numpy.random import random, randint, normal, shuffle, choice as randchoice
import os  # handy system and path functions
import sys  # to get file system encoding

from psychopy.hardware import keyboard

# --- Setup global variables (available in all functions) ---
# create a device manager to handle hardware (keyboards, mice, mirophones, speakers, etc.)
deviceManager = hardware.DeviceManager()
# ensure that relative paths start from the same directory as this script
_thisDir = os.path.dirname(os.path.abspath(__file__))
# store info about the experiment session
psychopyVersion = '2026.2.5'
expName = 'ThreeSquared Tasks'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'ID': '0000',
    'Session Number': '0',
    'date|hid': data.getDateStr(),
    'expName|hid': expName,
    'expVersion|hid': expVersion,
    'psychopyVersion|hid': psychopyVersion,
}

# --- Define some variables which will change depending on pilot mode ---
'''
To run in pilot mode, either use the run/pilot toggle in Builder, Coder and Runner, 
or run the experiment with `--pilot` as an argument. To change what pilot 
#mode does, check out the 'Pilot mode' tab in preferences.
'''
# work out from system args whether we are running in pilot mode
PILOTING = core.setPilotModeFromArgs()
# start off with values from experiment settings
_fullScr = True
_winSize = (1024, 768)
# if in pilot mode, apply overrides according to preferences
if PILOTING:
    # force windowed mode
    if prefs.piloting['forceWindowed']:
        _fullScr = False
        # set window size
        _winSize = prefs.piloting['forcedWindowSize']

def showExpInfoDlg(expInfo):
    """
    Show participant info dialog.
    Parameters
    ==========
    expInfo : dict
        Information about this experiment.
    
    Returns
    ==========
    dict
        Information about this experiment.
    """
    # show participant info dialog
    dlg = gui.DlgFromDict(
        dictionary=expInfo, sortKeys=False, title=expName, alwaysOnTop=True
    )
    if dlg.OK == False:
        core.quit()  # user pressed cancel
    # return expInfo
    return expInfo


def setupData(expInfo, dataDir=None):
    """
    Make an ExperimentHandler to handle trials and saving.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    dataDir : Path, str or None
        Folder to save the data to, leave as None to create a folder in the current directory.    
    Returns
    ==========
    psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    # remove dialog-specific syntax from expInfo
    for key, val in expInfo.copy().items():
        newKey, _ = data.utils.parsePipeSyntax(key)
        expInfo[newKey] = expInfo.pop(key)
    
    # data file name stem = absolute path + name; later add .psyexp, .csv, .log, etc
    if dataDir is None:
        dataDir = _thisDir
    filename = u'data/%s_%s_%s' % (expInfo['ID'], expName, expInfo['date'])
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='C:\\Experiments\\PsychoPy\\Three Squared Attention Control Tasks\\ThreeSquared Tasks.py',
        savePickle=True, saveWideText=True,
        dataFileName=dataDir + os.sep + filename, sortColumns='time'
    )
    # store pilot mode in data file
    thisExp.addData('piloting', PILOTING, priority=priority.LOW)
    thisExp.setPriority('thisRow.t', priority.CRITICAL)
    thisExp.setPriority('expName', priority.LOW)
    # return experiment handler
    return thisExp


def setupLogging(filename):
    """
    Setup a log file and tell it what level to log at.
    
    Parameters
    ==========
    filename : str or pathlib.Path
        Filename to save log file and data files as, doesn't need an extension.
    
    Returns
    ==========
    psychopy.logging.LogFile
        Text stream to receive inputs from the logging system.
    """
    # set how much information should be printed to the console / app
    if PILOTING:
        logging.console.setLevel(
            prefs.piloting['pilotConsoleLoggingLevel']
        )
    else:
        logging.console.setLevel('warning')
    # save a log file for detail verbose info
    logFile = logging.LogFile(filename+'.log')
    if PILOTING:
        logFile.setLevel(
            prefs.piloting['pilotLoggingLevel']
        )
    else:
        logFile.setLevel(
            logging.getLevel('info')
        )
    
    return logFile


def setupWindow(expInfo=None, win=None):
    """
    Setup the Window
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    win : psychopy.visual.Window
        Window to setup - leave as None to create a new window.
    
    Returns
    ==========
    psychopy.visual.Window
        Window in which to run this experiment.
    """
    if PILOTING:
        logging.debug('Fullscreen settings ignored as running in pilot mode.')
    
    if win is None:
        # if not given a window to setup, make one
        win = visual.Window(
            size=_winSize, fullscr=_fullScr, screen=0,
            winType='pyglet', allowGUI=False, allowStencil=False,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='height',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'height'
    if expInfo is not None:
        # get/measure frame rate if not already in expInfo
        if win._monitorFrameRate is None:
            win._monitorFrameRate = win.getActualFrameRate(infoMsg='Attempting to measure frame rate of screen, please wait...')
        expInfo['frameRate'] = win._monitorFrameRate
    win.hideMessage()
    if PILOTING:
        # show a visual indicator if we're in piloting mode
        if prefs.piloting['showPilotingIndicator']:
            win.showPilotingIndicator()
        # always show the mouse in piloting mode
        if prefs.piloting['forceMouseVisible']:
            win.mouseVisible = True
    
    return win


def setupDevices(expInfo, thisExp, win):
    """
    Setup whatever devices are available (mouse, keyboard, speaker, eyetracker, etc.) and add them to 
    the device manager (deviceManager)
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window in which to run this experiment.
    Returns
    ==========
    bool
        True if completed successfully.
    """
    # --- Setup input devices ---
    ioConfig = {}
    ioSession = ioServer = eyetracker = None
    
    # store ioServer object in the device manager
    deviceManager.ioServer = ioServer
    
    # create a default keyboard (e.g. to check for escape)
    if deviceManager.getDevice('defaultKeyboard') is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='ptb'
        )
    # return True if completed successfully
    return True

def pauseExperiment(thisExp, win=None, timers=[], currentRoutine=None):
    """
    Pause this experiment, preventing the flow from advancing to the next routine until resumed.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    timers : list, tuple
        List of timers to reset once pausing is finished.
    currentRoutine : psychopy.data.Routine
        Current Routine we are in at time of pausing, if any. This object tells PsychoPy what Components to pause/play/dispatch.
    """
    # if we are not paused, do nothing
    if thisExp.status != PAUSED:
        return
    
    # start a timer to figure out how long we're paused for
    pauseTimer = core.Clock()
    # pause any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.pause()
    # make sure we have a keyboard
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        defaultKeyboard = deviceManager.addKeyboard(
            deviceClass='keyboard',
            deviceName='defaultKeyboard',
            backend='PsychToolbox',
        )
    # run a while loop while we wait to unpause
    while thisExp.status == PAUSED:
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=['escape']):
            endExperiment(thisExp, win=win)
        # dispatch messages on response components
        if currentRoutine is not None:
            for comp in currentRoutine.getDispatchComponents():
                comp.device.dispatchMessages()
        # sleep 1ms so other threads can execute
        clock.time.sleep(0.001)
    # if stop was requested while paused, quit
    if thisExp.status == FINISHED:
        endExperiment(thisExp, win=win)
    # resume any playback components
    if currentRoutine is not None:
        for comp in currentRoutine.getPlaybackComponents():
            comp.play()
    # reset any timers
    for timer in timers:
        timer.addTime(-pauseTimer.getTime())


def run(expInfo, thisExp, win, globalClock=None, thisSession=None):
    """
    Run the experiment flow.
    
    Parameters
    ==========
    expInfo : dict
        Information about this experiment, created by the `setupExpInfo` function.
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    psychopy.visual.Window
        Window in which to run this experiment.
    globalClock : psychopy.core.clock.Clock or None
        Clock to get global time from - supply None to make a new one.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    # mark experiment as started
    thisExp.status = STARTED
    # update experiment info
    expInfo['date'] = data.getDateStr()
    expInfo['expName'] = expName
    expInfo['expVersion'] = expVersion
    expInfo['psychopyVersion'] = psychopyVersion
    # make sure window is set to foreground to prevent losing focus
    win.winHandle.activate()
    # make sure variables created by exec are available globally
    exec = environmenttools.setExecEnvironment(globals())
    # get device handles from dict of input devices
    ioServer = deviceManager.ioServer
    # get/create a default keyboard (e.g. to check for escape)
    defaultKeyboard = deviceManager.getDevice('defaultKeyboard')
    if defaultKeyboard is None:
        deviceManager.addDevice(
            deviceClass='keyboard', deviceName='defaultKeyboard', backend='PsychToolbox'
        )
    eyetracker = deviceManager.getDevice('eyetracker')
    # make sure we're running in the directory for this experiment
    os.chdir(_thisDir)
    # get filename from ExperimentHandler for convenience
    filename = thisExp.dataFileName
    frameTolerance = 0.001  # how close to onset before 'same' frame
    endExpNow = False  # flag for 'escape' or other condition => quit the exp
    # get frame duration from frame rate in expInfo
    if 'frameRate' in expInfo and expInfo['frameRate'] is not None:
        frameDur = 1.0 / round(expInfo['frameRate'])
    else:
        frameDur = 1.0 / 60.0  # could not measure, so guess
    
    # Start Code - component code to be run after the window creation
    
    # --- Initialize components for Routine "welcome" ---
    # Run 'Begin Experiment' code from set_variables
    # Customizable settings
    prac_time = 30
    crit_time = 120
    prac_MinScore = 5
    prac_timeLimit = 4
    
    # Load SFX
    from psychopy import sound
    correct_sound = sound.Sound('stim/CorrectSFX.wav')
    incorrect_sound = sound.Sound('stim/IncorrectSFX.wav')
    
    # Load clocks
    from psychopy import core
    trialClock = core.Clock()
    runningClock = core.Clock()
    
    # Reset variables
    feedback_txt = "0"
    score_feedback = "0"
    Trial = 0
    ACC = 0
    score = 0
    pass_prac = 0
    time_out = 0
    skipStroop = False
    skipFlanker = False
    
    Fully_Congruent_Correct = 0
    Fully_Incongruent_Correct = 0
    StimCongruent_RespIncongruent_Correct = 0
    StimIncongruent_RespCongruent_Correct = 0
    
    Fully_Congruent_Incorrect = 0
    Fully_Incongruent_Incorrect = 0
    StimCongruent_RespIncongruent_Incorrect = 0
    StimIncongruent_RespCongruent_Incorrect = 0
    
    PracRepeats = 0
    welcome_txt = visual.TextStim(win=win, name='welcome_txt',
        text='Welcome to the task!',
        font='Arial',
        pos=(0, 0.2), draggable=False, height=0.08, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    welcome_txt2 = visual.TextStim(win=win, name='welcome_txt2',
        text='You will complete three games.\nEach game is about 3 minutes long.\nPress the Spacebar to view the instructions for the first game.',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    begin_Stroop = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "prac_instructions_Stroop" ---
    prac_instructions1_Stroop = visual.TextStim(win=win, name='prac_instructions1_Stroop',
        text='Look at the color of the top word. Select the text that says that color from the two options below. You will start with 30 seconds of practice trials. A minimum score of 5 is needed to unlock the critical trials. Try to respond quickly. You will see GO FASTER if you do not respond fast enough.\nPress the Spacebar to begin the practice trials.',
        font='Arial',
        pos=(0, 0.285), draggable=False, height=0.035, wrapWidth=1.35, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    prac_instructions2_Stroop = visual.TextStim(win=win, name='prac_instructions2_Stroop',
        text='To select this option,\npress Q',
        font='Arial',
        pos=(-0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    prac_instructions3_Stroop = visual.TextStim(win=win, name='prac_instructions3_Stroop',
        text='To select this option,\npress P',
        font='Arial',
        pos=(0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    prac_instructions4_Stroop = visual.TextStim(win=win, name='prac_instructions4_Stroop',
        text='Text says blue',
        font='Arial',
        pos=(-0.45, -0.12), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    prac_instructions5_Stroop = visual.TextStim(win=win, name='prac_instructions5_Stroop',
        text='Text says red',
        font='Arial',
        pos=(0.45, -0.12), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    prac_instructions6_Stroop = visual.TextStim(win=win, name='prac_instructions6_Stroop',
        text='Color is red',
        font='Arial',
        pos=(0, 0.1), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    prac_example_stim1_Stroop = visual.ImageStim(
        win=win,
        name='prac_example_stim1_Stroop', 
        image='stim/TextBlue_ColorRed.png', mask=None, anchor='center',
        ori=0.0, pos=(0, -0.03), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    prac_example_resp1_Stroop = visual.ImageStim(
        win=win,
        name='prac_example_resp1_Stroop', 
        image='stim/TextBlue_ColorRed.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    prac_example_resp2_Stroop = visual.ImageStim(
        win=win,
        name='prac_example_resp2_Stroop', 
        image='stim/TextRed_ColorBlue.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    prac_example_feedback1_Stroop = visual.ImageStim(
        win=win,
        name='prac_example_feedback1_Stroop', 
        image='stim/Incorrect.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-10.0)
    prac_example_feedback2_Stroop = visual.ImageStim(
        win=win,
        name='prac_example_feedback2_Stroop', 
        image='stim/Correct.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-11.0)
    begin_prac_Stroop = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # create some handy timers
    
    # global clock to track the time since experiment started
    if globalClock is None:
        # create a clock if not given one
        globalClock = core.Clock()
    if isinstance(globalClock, str):
        # if given a string, make a clock accoridng to it
        if globalClock == 'float':
            # get timestamps as a simple value
            globalClock = core.Clock(format='float')
        elif globalClock == 'iso':
            # get timestamps in ISO format
            globalClock = core.Clock(format='%Y-%m-%d_%H:%M:%S.%f%z')
        else:
            # get timestamps in a custom format
            globalClock = core.Clock(format=globalClock)
    if ioServer is not None:
        ioServer.syncClock(globalClock)
    logging.setDefaultClock(globalClock)
    if eyetracker is not None:
        eyetracker.enableEventReporting()
    # routine timer to track time remaining of each (possibly non-slip) routine
    routineTimer = core.Clock()
    win.flip()  # flip window to reset last flip timer
    # store the exact time the global clock started
    expInfo['expStart'] = data.getDateStr(
        format='%Y-%m-%d %Hh%M.%S.%f %z', fractionalSecondDigits=6
    )
    
    # --- Prepare to start Routine "welcome" ---
    # create an object to store info about Routine welcome
    welcome = data.Routine(
        name='welcome',
        components=[welcome_txt, welcome_txt2, begin_Stroop],
    )
    welcome.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from save_platform
    thisExp.addData("Platform","Local")
    # create starting attributes for begin_Stroop
    begin_Stroop.keys = []
    begin_Stroop.rt = []
    _begin_Stroop_allKeys = []
    # store start times for welcome
    welcome.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    welcome.tStart = globalClock.getTime(format='float')
    welcome.status = STARTED
    welcome.maxDuration = None
    # keep track of which components have finished
    welcomeComponents = welcome.components
    for thisComponent in welcome.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "welcome" ---
    thisExp.currentRoutine = welcome
    welcome.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *welcome_txt* updates
        
        # if welcome_txt is starting this frame...
        if welcome_txt.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            welcome_txt.frameNStart = frameN  # exact frame index
            welcome_txt.tStart = t  # local t and not account for scr refresh
            welcome_txt.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(welcome_txt, 'tStartRefresh')  # time at next scr refresh
            # update status
            welcome_txt.status = STARTED
            welcome_txt.setAutoDraw(True)
        
        # if welcome_txt is active this frame...
        if welcome_txt.status == STARTED:
            # update params
            pass
        
        # *welcome_txt2* updates
        
        # if welcome_txt2 is starting this frame...
        if welcome_txt2.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            welcome_txt2.frameNStart = frameN  # exact frame index
            welcome_txt2.tStart = t  # local t and not account for scr refresh
            welcome_txt2.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(welcome_txt2, 'tStartRefresh')  # time at next scr refresh
            # update status
            welcome_txt2.status = STARTED
            welcome_txt2.setAutoDraw(True)
        
        # if welcome_txt2 is active this frame...
        if welcome_txt2.status == STARTED:
            # update params
            pass
        
        # *begin_Stroop* updates
        
        # if begin_Stroop is starting this frame...
        if begin_Stroop.status == NOT_STARTED and t >= 1.5-frameTolerance:
            # keep track of start time/frame for later
            begin_Stroop.frameNStart = frameN  # exact frame index
            begin_Stroop.tStart = t  # local t and not account for scr refresh
            begin_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(begin_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            begin_Stroop.status = STARTED
            # keyboard checking is just starting
            begin_Stroop.clock.reset()  # now t=0
        if begin_Stroop.status == STARTED:
            theseKeys = begin_Stroop.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _begin_Stroop_allKeys.extend(theseKeys)
            if len(_begin_Stroop_allKeys):
                begin_Stroop.keys = _begin_Stroop_allKeys[-1].name  # just the last key pressed
                begin_Stroop.rt = _begin_Stroop_allKeys[-1].rt
                begin_Stroop.duration = _begin_Stroop_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=welcome,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            welcome.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if welcome.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in welcome.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "welcome" ---
    for thisComponent in welcome.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for welcome
    welcome.tStop = globalClock.getTime(format='float')
    welcome.tStopRefresh = tThisFlipGlobal
    thisExp.nextEntry()
    # the Routine "welcome" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "prac_instructions_Stroop" ---
    # create an object to store info about Routine prac_instructions_Stroop
    prac_instructions_Stroop = data.Routine(
        name='prac_instructions_Stroop',
        components=[prac_instructions1_Stroop, prac_instructions2_Stroop, prac_instructions3_Stroop, prac_instructions4_Stroop, prac_instructions5_Stroop, prac_instructions6_Stroop, prac_example_stim1_Stroop, prac_example_resp1_Stroop, prac_example_resp2_Stroop, prac_example_feedback1_Stroop, prac_example_feedback2_Stroop, begin_prac_Stroop],
    )
    prac_instructions_Stroop.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from skipCode1_Stroop
    if skipStroop == True:
        continueRoutine = False
    # create starting attributes for begin_prac_Stroop
    begin_prac_Stroop.keys = []
    begin_prac_Stroop.rt = []
    _begin_prac_Stroop_allKeys = []
    # store start times for prac_instructions_Stroop
    prac_instructions_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    prac_instructions_Stroop.tStart = globalClock.getTime(format='float')
    prac_instructions_Stroop.status = STARTED
    prac_instructions_Stroop.maxDuration = None
    # keep track of which components have finished
    prac_instructions_StroopComponents = prac_instructions_Stroop.components
    for thisComponent in prac_instructions_Stroop.components:
        thisComponent.tStart = None
        thisComponent.tStop = None
        thisComponent.tStartRefresh = None
        thisComponent.tStopRefresh = None
        if hasattr(thisComponent, 'status'):
            thisComponent.status = NOT_STARTED
    # reset timers
    t = 0
    _timeToFirstFrame = win.getFutureFlipTime(clock="now")
    frameN = -1
    
    # --- Run Routine "prac_instructions_Stroop" ---
    thisExp.currentRoutine = prac_instructions_Stroop
    prac_instructions_Stroop.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *prac_instructions1_Stroop* updates
        
        # if prac_instructions1_Stroop is starting this frame...
        if prac_instructions1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions1_Stroop.frameNStart = frameN  # exact frame index
            prac_instructions1_Stroop.tStart = t  # local t and not account for scr refresh
            prac_instructions1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions1_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions1_Stroop.status = STARTED
            prac_instructions1_Stroop.setAutoDraw(True)
        
        # if prac_instructions1_Stroop is active this frame...
        if prac_instructions1_Stroop.status == STARTED:
            # update params
            pass
        
        # *prac_instructions2_Stroop* updates
        
        # if prac_instructions2_Stroop is starting this frame...
        if prac_instructions2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions2_Stroop.frameNStart = frameN  # exact frame index
            prac_instructions2_Stroop.tStart = t  # local t and not account for scr refresh
            prac_instructions2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions2_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions2_Stroop.status = STARTED
            prac_instructions2_Stroop.setAutoDraw(True)
        
        # if prac_instructions2_Stroop is active this frame...
        if prac_instructions2_Stroop.status == STARTED:
            # update params
            pass
        
        # *prac_instructions3_Stroop* updates
        
        # if prac_instructions3_Stroop is starting this frame...
        if prac_instructions3_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions3_Stroop.frameNStart = frameN  # exact frame index
            prac_instructions3_Stroop.tStart = t  # local t and not account for scr refresh
            prac_instructions3_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions3_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions3_Stroop.status = STARTED
            prac_instructions3_Stroop.setAutoDraw(True)
        
        # if prac_instructions3_Stroop is active this frame...
        if prac_instructions3_Stroop.status == STARTED:
            # update params
            pass
        
        # *prac_instructions4_Stroop* updates
        
        # if prac_instructions4_Stroop is starting this frame...
        if prac_instructions4_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions4_Stroop.frameNStart = frameN  # exact frame index
            prac_instructions4_Stroop.tStart = t  # local t and not account for scr refresh
            prac_instructions4_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions4_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions4_Stroop.status = STARTED
            prac_instructions4_Stroop.setAutoDraw(True)
        
        # if prac_instructions4_Stroop is active this frame...
        if prac_instructions4_Stroop.status == STARTED:
            # update params
            pass
        
        # *prac_instructions5_Stroop* updates
        
        # if prac_instructions5_Stroop is starting this frame...
        if prac_instructions5_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions5_Stroop.frameNStart = frameN  # exact frame index
            prac_instructions5_Stroop.tStart = t  # local t and not account for scr refresh
            prac_instructions5_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions5_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions5_Stroop.status = STARTED
            prac_instructions5_Stroop.setAutoDraw(True)
        
        # if prac_instructions5_Stroop is active this frame...
        if prac_instructions5_Stroop.status == STARTED:
            # update params
            pass
        
        # *prac_instructions6_Stroop* updates
        
        # if prac_instructions6_Stroop is starting this frame...
        if prac_instructions6_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions6_Stroop.frameNStart = frameN  # exact frame index
            prac_instructions6_Stroop.tStart = t  # local t and not account for scr refresh
            prac_instructions6_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions6_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions6_Stroop.status = STARTED
            prac_instructions6_Stroop.setAutoDraw(True)
        
        # if prac_instructions6_Stroop is active this frame...
        if prac_instructions6_Stroop.status == STARTED:
            # update params
            pass
        
        # *prac_example_stim1_Stroop* updates
        
        # if prac_example_stim1_Stroop is starting this frame...
        if prac_example_stim1_Stroop.status == NOT_STARTED and t >= 0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_stim1_Stroop.frameNStart = frameN  # exact frame index
            prac_example_stim1_Stroop.tStart = t  # local t and not account for scr refresh
            prac_example_stim1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_stim1_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_stim1_Stroop.status = STARTED
            prac_example_stim1_Stroop.setAutoDraw(True)
        
        # if prac_example_stim1_Stroop is active this frame...
        if prac_example_stim1_Stroop.status == STARTED:
            # update params
            pass
        
        # *prac_example_resp1_Stroop* updates
        
        # if prac_example_resp1_Stroop is starting this frame...
        if prac_example_resp1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_resp1_Stroop.frameNStart = frameN  # exact frame index
            prac_example_resp1_Stroop.tStart = t  # local t and not account for scr refresh
            prac_example_resp1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_resp1_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_resp1_Stroop.status = STARTED
            prac_example_resp1_Stroop.setAutoDraw(True)
        
        # if prac_example_resp1_Stroop is active this frame...
        if prac_example_resp1_Stroop.status == STARTED:
            # update params
            pass
        
        # *prac_example_resp2_Stroop* updates
        
        # if prac_example_resp2_Stroop is starting this frame...
        if prac_example_resp2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_resp2_Stroop.frameNStart = frameN  # exact frame index
            prac_example_resp2_Stroop.tStart = t  # local t and not account for scr refresh
            prac_example_resp2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_resp2_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_resp2_Stroop.status = STARTED
            prac_example_resp2_Stroop.setAutoDraw(True)
        
        # if prac_example_resp2_Stroop is active this frame...
        if prac_example_resp2_Stroop.status == STARTED:
            # update params
            pass
        
        # *prac_example_feedback1_Stroop* updates
        
        # if prac_example_feedback1_Stroop is starting this frame...
        if prac_example_feedback1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_feedback1_Stroop.frameNStart = frameN  # exact frame index
            prac_example_feedback1_Stroop.tStart = t  # local t and not account for scr refresh
            prac_example_feedback1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_feedback1_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_feedback1_Stroop.status = STARTED
            prac_example_feedback1_Stroop.setAutoDraw(True)
        
        # if prac_example_feedback1_Stroop is active this frame...
        if prac_example_feedback1_Stroop.status == STARTED:
            # update params
            pass
        
        # *prac_example_feedback2_Stroop* updates
        
        # if prac_example_feedback2_Stroop is starting this frame...
        if prac_example_feedback2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_feedback2_Stroop.frameNStart = frameN  # exact frame index
            prac_example_feedback2_Stroop.tStart = t  # local t and not account for scr refresh
            prac_example_feedback2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_feedback2_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_feedback2_Stroop.status = STARTED
            prac_example_feedback2_Stroop.setAutoDraw(True)
        
        # if prac_example_feedback2_Stroop is active this frame...
        if prac_example_feedback2_Stroop.status == STARTED:
            # update params
            pass
        
        # *begin_prac_Stroop* updates
        
        # if begin_prac_Stroop is starting this frame...
        if begin_prac_Stroop.status == NOT_STARTED and t >= 3-frameTolerance:
            # keep track of start time/frame for later
            begin_prac_Stroop.frameNStart = frameN  # exact frame index
            begin_prac_Stroop.tStart = t  # local t and not account for scr refresh
            begin_prac_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(begin_prac_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            begin_prac_Stroop.status = STARTED
            # keyboard checking is just starting
            begin_prac_Stroop.clock.reset()  # now t=0
        if begin_prac_Stroop.status == STARTED:
            theseKeys = begin_prac_Stroop.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _begin_prac_Stroop_allKeys.extend(theseKeys)
            if len(_begin_prac_Stroop_allKeys):
                begin_prac_Stroop.keys = _begin_prac_Stroop_allKeys[-1].name  # just the last key pressed
                begin_prac_Stroop.rt = _begin_prac_Stroop_allKeys[-1].rt
                begin_prac_Stroop.duration = _begin_prac_Stroop_allKeys[-1].duration
                # a response ends the routine
                continueRoutine = False
        
        # check for quit (typically the Esc key)
        if defaultKeyboard.getKeys(keyList=["escape"]):
            thisExp.status = FINISHED
        if thisExp.status == FINISHED or endExpNow:
            endExperiment(thisExp, win=win)
            return
        # pause experiment here if requested
        if thisExp.status == PAUSED:
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[routineTimer, globalClock], 
                currentRoutine=prac_instructions_Stroop,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            prac_instructions_Stroop.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if prac_instructions_Stroop.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in prac_instructions_Stroop.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "prac_instructions_Stroop" ---
    for thisComponent in prac_instructions_Stroop.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for prac_instructions_Stroop
    prac_instructions_Stroop.tStop = globalClock.getTime(format='float')
    prac_instructions_Stroop.tStopRefresh = tThisFlipGlobal
    # Run 'End Routine' code from runningClock_Stroop
    runningClock.reset()
    thisExp.nextEntry()
    # the Routine "prac_instructions_Stroop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # mark experiment as finished
    endExperiment(thisExp, win=win)


def saveData(thisExp):
    """
    Save data from this experiment
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    """
    filename = thisExp.dataFileName
    # these shouldn't be strictly necessary (should auto-save)
    thisExp.saveAsWideText(filename + '.csv', delim='comma')
    thisExp.saveAsPickle(filename)


def endExperiment(thisExp, win=None):
    """
    End this experiment, performing final shut down operations.
    
    This function does NOT close the window or end the Python process - use `quit` for this.
    
    Parameters
    ==========
    thisExp : psychopy.data.ExperimentHandler
        Handler object for this experiment, contains the data to save and information about 
        where to save it to.
    win : psychopy.visual.Window
        Window for this experiment.
    """
    # stop any playback components
    if thisExp.currentRoutine is not None:
        for comp in thisExp.currentRoutine.getPlaybackComponents():
            comp.stop()
    if win is not None:
        # remove autodraw from all current components
        win.clearAutoDraw()
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed
        win.flip()
    # return console logger level to WARNING
    logging.console.setLevel(logging.WARNING)
    # mark experiment handler as finished
    thisExp.status = FINISHED
    # run any 'at exit' functions
    for fcn in runAtExit:
        fcn()
    logging.flush()


def quit(thisExp, win=None, thisSession=None):
    """
    Fully quit, closing the window and ending the Python process.
    
    Parameters
    ==========
    win : psychopy.visual.Window
        Window to close.
    thisSession : psychopy.session.Session or None
        Handle of the Session object this experiment is being run from, if any.
    """
    thisExp.abort()  # or data files will save again on exit
    # make sure everything is closed down
    if win is not None:
        # Flip one final time so any remaining win.callOnFlip() 
        # and win.timeOnFlip() tasks get executed before quitting
        win.flip()
        win.close()
    logging.flush()
    if thisSession is not None:
        thisSession.stop()
    # terminate Python process
    core.quit()


# if running this experiment as a script...
if __name__ == '__main__':
    # call all functions in order
    expInfo = showExpInfoDlg(expInfo=expInfo)
    thisExp = setupData(expInfo=expInfo)
    logFile = setupLogging(filename=thisExp.dataFileName)
    win = setupWindow(expInfo=expInfo)
    setupDevices(expInfo=expInfo, thisExp=thisExp, win=win)
    run(
        expInfo=expInfo, 
        thisExp=thisExp, 
        win=win,
        globalClock='float'
    )
    saveData(thisExp=thisExp)
    quit(thisExp=thisExp, win=win)

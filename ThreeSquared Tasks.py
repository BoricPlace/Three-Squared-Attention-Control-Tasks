#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2026.2.5),
    on December 01, 2026, at 10:13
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
        originPath='C:\\Users\\cgoist\\Experiments\\PsychoPy\\Three Squared Attention Control Tasks\\ThreeSquared Tasks.py',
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
    
    # --- Initialize components for Routine "prac_countdown_Stroop" ---
    pracCount3_Stroop = visual.TextStim(win=win, name='pracCount3_Stroop',
        text='3',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    pracCount2_Stroop = visual.TextStim(win=win, name='pracCount2_Stroop',
        text='2',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    pracCount1_Stroop = visual.TextStim(win=win, name='pracCount1_Stroop',
        text='1',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    pracCount_heading_Stroop = visual.TextStim(win=win, name='pracCount_heading_Stroop',
        text='Practice Trials',
        font='Arial',
        pos=(0, 0.35), draggable=False, height=0.06, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    
    # --- Initialize components for Routine "prac_trials_Stroop" ---
    prac_stim_Stroop = visual.ImageStim(
        win=win,
        name='prac_stim_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    prac_resp1_Stroop = visual.ImageStim(
        win=win,
        name='prac_resp1_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    prac_resp2_Stroop = visual.ImageStim(
        win=win,
        name='prac_resp2_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    prac_resp_Stroop = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    prac_score_heading_Stroop = visual.TextStim(win=win, name='prac_score_heading_Stroop',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    prac_score_value_Stroop = visual.TextStim(win=win, name='prac_score_value_Stroop',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    prac_time_remaining1_Stroop = visual.Progress(
        win, name='prac_time_remaining1_Stroop',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-8
    )
    
    # --- Initialize components for Routine "tooSlow_Stroop" ---
    go_faster_Stroop = visual.TextStim(win=win, name='go_faster_Stroop',
        text='GO FASTER',
        font='Arial',
        pos=(0, 0.05), draggable=False, height=0.07, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    timeOut_score_Stroop = visual.TextStim(win=win, name='timeOut_score_Stroop',
        text='Score -1',
        font='Arial',
        pos=(0, -0.05), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    prac_time_remaining2_Stroop = visual.Progress(
        win, name='prac_time_remaining2_Stroop',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-3
    )
    prac_score_heading2_Stroop = visual.TextStim(win=win, name='prac_score_heading2_Stroop',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    prac_score_value2_Stroop = visual.TextStim(win=win, name='prac_score_value2_Stroop',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    
    # --- Initialize components for Routine "prac_feedback_Stroop" ---
    prac_stim_feedback_Stroop = visual.ImageStim(
        win=win,
        name='prac_stim_feedback_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    prac_resp1_feedback_Stroop = visual.ImageStim(
        win=win,
        name='prac_resp1_feedback_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    prac_resp2_feedback_Stroop = visual.ImageStim(
        win=win,
        name='prac_resp2_feedback_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    prac_feedback_text_Stroop = visual.TextStim(win=win, name='prac_feedback_text_Stroop',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    prac_feedback_text2_Stroop = visual.TextStim(win=win, name='prac_feedback_text2_Stroop',
        text='',
        font='Arial',
        pos=(0, -0.1), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    prac_feedback1_Stroop = visual.ImageStim(
        win=win,
        name='prac_feedback1_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, 0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    prac_feedback2_Stroop = visual.ImageStim(
        win=win,
        name='prac_feedback2_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, 0.0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    prac_score_heading3_Stroop = visual.TextStim(win=win, name='prac_score_heading3_Stroop',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-9.0);
    prac_score_value3_Stroop = visual.TextStim(win=win, name='prac_score_value3_Stroop',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-10.0);
    prac_time_remaining3_Stroop = visual.Progress(
        win, name='prac_time_remaining3_Stroop',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-11
    )
    
    # --- Initialize components for Routine "pass_or_fail_Stroop" ---
    
    # --- Initialize components for Routine "prac_failed_Stroop" ---
    prac_failed_instructions1_Stroop = visual.TextStim(win=win, name='prac_failed_instructions1_Stroop',
        text='You did not reach the minimum score of 5 to unlock the critical trials. \nPlease review the instructions again.\nSee what color the top word is. Select the text that says that color from the two options below. Try to respond quickly. You will see GO FASTER if you do not respond fast enough. \nPress the Spacebar to repeat the practice trials.',
        font='Arial',
        pos=(0, 0.285), draggable=False, height=0.035, wrapWidth=1.35, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    prac_failed_instructions2_Stroop = visual.TextStim(win=win, name='prac_failed_instructions2_Stroop',
        text='To select the left option,\npress Q',
        font='Arial',
        pos=(-0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    prac_failed_instructions3_Stroop = visual.TextStim(win=win, name='prac_failed_instructions3_Stroop',
        text='To select the right option,\npress P',
        font='Arial',
        pos=(0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    prac_failed_instructions4_Stroop = visual.TextStim(win=win, name='prac_failed_instructions4_Stroop',
        text='Text says blue',
        font='Arial',
        pos=(-0.45, -0.12), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    prac_failed_instructions5_Stroop = visual.TextStim(win=win, name='prac_failed_instructions5_Stroop',
        text='Text says red',
        font='Arial',
        pos=(0.45, -0.12), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    prac_failed_instructions6_Stroop = visual.TextStim(win=win, name='prac_failed_instructions6_Stroop',
        text='Color is red',
        font='Arial',
        pos=(0, 0.1), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    prac_failed_stim1_Stroop = visual.ImageStim(
        win=win,
        name='prac_failed_stim1_Stroop', 
        image='stim/TextBlue_ColorRed.png', mask=None, anchor='center',
        ori=0.0, pos=(0, -0.03), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    prac_failed_resp1_Stroop = visual.ImageStim(
        win=win,
        name='prac_failed_resp1_Stroop', 
        image='stim/TextBlue_ColorRed.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    prac_failed_resp2_Stroop = visual.ImageStim(
        win=win,
        name='prac_failed_resp2_Stroop', 
        image='stim/TextRed_ColorBlue.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-10.0)
    prac_failed_feedback1_Stroop = visual.ImageStim(
        win=win,
        name='prac_failed_feedback1_Stroop', 
        image='stim/Incorrect.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-11.0)
    prac_failed_feedback2_Stroop = visual.ImageStim(
        win=win,
        name='prac_failed_feedback2_Stroop', 
        image='stim/Correct.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-12.0)
    prac_failed_key_Stroop = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "prac_passed_Stroop" ---
    crit_instructions1_Stroop = visual.TextStim(win=win, name='crit_instructions1_Stroop',
        text='Now you are ready to begin the critical trials.\nPlease review the instructions one more time.\nYou will have 120 seconds to earn as many points as possible. Look at the color of the top word. Select the text that says that color from the two options below. \nPress the Spacebar to begin.',
        font='Arial',
        pos=(0, 0.3), draggable=False, height=0.035, wrapWidth=1.35, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    crit_instructions2_Stroop = visual.TextStim(win=win, name='crit_instructions2_Stroop',
        text='To select this option,\npress Q',
        font='Arial',
        pos=(-0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    crit_instructions3_Stroop = visual.TextStim(win=win, name='crit_instructions3_Stroop',
        text='To select this option,\npress P',
        font='Arial',
        pos=(0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    crit_instructions4_Stroop = visual.TextStim(win=win, name='crit_instructions4_Stroop',
        text='Text says blue',
        font='Arial',
        pos=(-0.45, -0.12), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    crit_instructions5_Stroop = visual.TextStim(win=win, name='crit_instructions5_Stroop',
        text='Text says red',
        font='Arial',
        pos=(0.45, -0.12), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    crit_instructions6_Stroop = visual.TextStim(win=win, name='crit_instructions6_Stroop',
        text='Color is blue',
        font='Arial',
        pos=(0, 0.1), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    crit_example_stim1_Stroop = visual.ImageStim(
        win=win,
        name='crit_example_stim1_Stroop', 
        image='stim/TextRed_ColorBlue.png', mask=None, anchor='center',
        ori=0.0, pos=(0, -0.03), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    crit_example_resp1_Stroop = visual.ImageStim(
        win=win,
        name='crit_example_resp1_Stroop', 
        image='stim/TextBlue_ColorRed.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    crit_example_resp2_Stroop = visual.ImageStim(
        win=win,
        name='crit_example_resp2_Stroop', 
        image='stim/TextRed_ColorBlue.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    crit_example_feedback1_Stroop = visual.ImageStim(
        win=win,
        name='crit_example_feedback1_Stroop', 
        image='stim/Correct.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-10.0)
    crit_example_feedback2_Stroop = visual.ImageStim(
        win=win,
        name='crit_example_feedback2_Stroop', 
        image='stim/Incorrect.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-11.0)
    begin_crit_Stroop = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "crit_countdown_Stroop" ---
    critCount3_Stroop = visual.TextStim(win=win, name='critCount3_Stroop',
        text='3',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    critCount2_Stroop = visual.TextStim(win=win, name='critCount2_Stroop',
        text='2',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    critCount1_Stroop = visual.TextStim(win=win, name='critCount1_Stroop',
        text='1',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    critCount_heading_Stroop = visual.TextStim(win=win, name='critCount_heading_Stroop',
        text='Critical Trials',
        font='Arial',
        pos=(0, 0.35), draggable=False, height=0.06, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    
    # --- Initialize components for Routine "crit_trials_Stroop" ---
    crit_stim_image_Stroop = visual.ImageStim(
        win=win,
        name='crit_stim_image_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    crit_resp1_image_Stroop = visual.ImageStim(
        win=win,
        name='crit_resp1_image_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    crit_resp2_image_Stroop = visual.ImageStim(
        win=win,
        name='crit_resp2_image_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    crit_resp_Stroop = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    crit_score_heading_Stroop = visual.TextStim(win=win, name='crit_score_heading_Stroop',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    crit_score_value_Stroop = visual.TextStim(win=win, name='crit_score_value_Stroop',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    crit_time_remaining1_Stroop = visual.Progress(
        win, name='crit_time_remaining1_Stroop',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-8
    )
    
    # --- Initialize components for Routine "crit_feedback_Stroop" ---
    crit_stim_feedback_Stroop = visual.ImageStim(
        win=win,
        name='crit_stim_feedback_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    crit_resp1_feedback_Stroop = visual.ImageStim(
        win=win,
        name='crit_resp1_feedback_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    crit_resp2_feedback_Stroop = visual.ImageStim(
        win=win,
        name='crit_resp2_feedback_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    crit_feedback_text1_Stroop = visual.TextStim(win=win, name='crit_feedback_text1_Stroop',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    crit_feedback_text2_Stroop = visual.TextStim(win=win, name='crit_feedback_text2_Stroop',
        text='',
        font='Arial',
        pos=(0, -0.1), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    crit_feedback1_Stroop = visual.ImageStim(
        win=win,
        name='crit_feedback1_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, 0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    crit_feedback2_Stroop = visual.ImageStim(
        win=win,
        name='crit_feedback2_Stroop', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, 0.0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    crit_score_heading2_Stroop = visual.TextStim(win=win, name='crit_score_heading2_Stroop',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-9.0);
    crit_score_value2_Stroop = visual.TextStim(win=win, name='crit_score_value2_Stroop',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-10.0);
    crit_time_remaining2_Stroop = visual.Progress(
        win, name='crit_time_remaining2_Stroop',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-11
    )
    
    # --- Initialize components for Routine "finished_Stroop" ---
    finished_text_Stroop = visual.TextStim(win=win, name='finished_text_Stroop',
        text='You have finished the first game!',
        font='Arial',
        pos=(0, 0.25), draggable=False, height=0.06, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    finished_text2_Stroop = visual.TextStim(win=win, name='finished_text2_Stroop',
        text='Press the Spacebar when you are ready to continue to the next game.',
        font='Arial',
        pos=(0, 0.15), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    final_score_Stroop = visual.TextStim(win=win, name='final_score_Stroop',
        text='Final Score:',
        font='Arial',
        pos=(0, 0.05), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    final_score_vlaue_Stroop = visual.TextStim(win=win, name='final_score_vlaue_Stroop',
        text='',
        font='Arial',
        pos=(0, -0.02), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    begin_Flanker = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "prac_instructions_Flanker" ---
    prac_instructions1_Flanker = visual.TextStim(win=win, name='prac_instructions1_Flanker',
        text='Look at the direction the outside arrows are pointing. From the two options below, select the one that has the middle arrow pointing in that direction. You will start with 30 seconds of practice trials. A minimum score of 5 is needed to unlock the critical trials. Try to respond quickly. You will see GO FASTER if you do not respond fast enough.\nPress the Spacebar to begin the practice trials.',
        font='Arial',
        pos=(0, 0.29), draggable=False, height=0.035, wrapWidth=1.35, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    prac_instructions2_Flanker = visual.TextStim(win=win, name='prac_instructions2_Flanker',
        text='To select this option,\npress Q',
        font='Arial',
        pos=(-0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    prac_instructions3_Flanker = visual.TextStim(win=win, name='prac_instructions3_Flanker',
        text='To select this option,\npress P',
        font='Arial',
        pos=(0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    prac_instructions4_Flanker = visual.TextStim(win=win, name='prac_instructions4_Flanker',
        text='Center arrow pointing left',
        font='Arial',
        pos=(-0.45, -0.12), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    prac_instructions5_Flanker = visual.TextStim(win=win, name='prac_instructions5_Flanker',
        text='Center arrow pointing right',
        font='Arial',
        pos=(0.45, -0.12), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    prac_instructions6_Flanker = visual.TextStim(win=win, name='prac_instructions6_Flanker',
        text='Outside arrows pointing right',
        font='Arial',
        pos=(0, 0.1), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    prac_example_stim1_Flanker = visual.ImageStim(
        win=win,
        name='prac_example_stim1_Flanker', 
        image='stim/FlankerRight_CenterLeft.png', mask=None, anchor='center',
        ori=0.0, pos=(0, -0.03), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    prac_example_resp1_Flanker = visual.ImageStim(
        win=win,
        name='prac_example_resp1_Flanker', 
        image='stim/FlankerRight_CenterLeft.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    prac_example_resp2_Flanker = visual.ImageStim(
        win=win,
        name='prac_example_resp2_Flanker', 
        image='stim/FlankerLeft_CenterRight.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    prac_example_feedback1_Flanker = visual.ImageStim(
        win=win,
        name='prac_example_feedback1_Flanker', 
        image='stim/Incorrect.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-10.0)
    prac_example_feedback2_Flanker = visual.ImageStim(
        win=win,
        name='prac_example_feedback2_Flanker', 
        image='stim/Correct.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-11.0)
    begin_prac_Flanker = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "prac_countdown_Flanker" ---
    pracCount3_Flanker = visual.TextStim(win=win, name='pracCount3_Flanker',
        text='3',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    pracCount2_Flanker = visual.TextStim(win=win, name='pracCount2_Flanker',
        text='2',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    pracCount1_Flanker = visual.TextStim(win=win, name='pracCount1_Flanker',
        text='1',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    pracCount_heading_Flanker = visual.TextStim(win=win, name='pracCount_heading_Flanker',
        text='Practice Trials',
        font='Arial',
        pos=(0, 0.35), draggable=False, height=0.06, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    
    # --- Initialize components for Routine "prac_trials_Flanker" ---
    prac_stim_Flanker = visual.ImageStim(
        win=win,
        name='prac_stim_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    prac_resp1_Flanker = visual.ImageStim(
        win=win,
        name='prac_resp1_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    prac_resp2_Flanker = visual.ImageStim(
        win=win,
        name='prac_resp2_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    prac_resp_Flanker = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    prac_score_heading_Flanker = visual.TextStim(win=win, name='prac_score_heading_Flanker',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    prac_score_value_Flanker = visual.TextStim(win=win, name='prac_score_value_Flanker',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    prac_time_remaining1_Flanker = visual.Progress(
        win, name='prac_time_remaining1_Flanker',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-8
    )
    
    # --- Initialize components for Routine "tooSlow_Flanker" ---
    go_faster_Flanker = visual.TextStim(win=win, name='go_faster_Flanker',
        text='GO FASTER',
        font='Arial',
        pos=(0, 0.05), draggable=False, height=0.07, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    timeOut_score_Flanker = visual.TextStim(win=win, name='timeOut_score_Flanker',
        text='Score -1',
        font='Arial',
        pos=(0, -0.05), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    prac_time_remaining2_Flanker = visual.Progress(
        win, name='prac_time_remaining2_Flanker',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-3
    )
    prac_score_heading2_Flanker = visual.TextStim(win=win, name='prac_score_heading2_Flanker',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    prac_score_value2_Flanker = visual.TextStim(win=win, name='prac_score_value2_Flanker',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    
    # --- Initialize components for Routine "prac_feedback_Flanker" ---
    prac_stim_feedback_Flanker = visual.ImageStim(
        win=win,
        name='prac_stim_feedback_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    prac_resp1_feedback_Flanker = visual.ImageStim(
        win=win,
        name='prac_resp1_feedback_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    prac_resp2_feedback_Flanker = visual.ImageStim(
        win=win,
        name='prac_resp2_feedback_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    prac_feedback_text_Flanker = visual.TextStim(win=win, name='prac_feedback_text_Flanker',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    prac_feedback_text2_Flanker = visual.TextStim(win=win, name='prac_feedback_text2_Flanker',
        text='',
        font='Arial',
        pos=(0, -0.1), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    prac_feedback1_Flanker = visual.ImageStim(
        win=win,
        name='prac_feedback1_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, 0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    prac_feedback2_Flanker = visual.ImageStim(
        win=win,
        name='prac_feedback2_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, 0.0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    prac_score_heading3_Flanker = visual.TextStim(win=win, name='prac_score_heading3_Flanker',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-9.0);
    prac_score_value3_Flanker = visual.TextStim(win=win, name='prac_score_value3_Flanker',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-10.0);
    prac_time_remaining3_Flanker = visual.Progress(
        win, name='prac_time_remaining3_Flanker',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-11
    )
    
    # --- Initialize components for Routine "pass_or_fail_Flanker" ---
    
    # --- Initialize components for Routine "prac_failed_Flanker" ---
    prac_failed_instructions1_Flanker = visual.TextStim(win=win, name='prac_failed_instructions1_Flanker',
        text='You did not reach the minimum score of 5 to unlock the critical trials. \nPlease review the instructions again.\nLook at the direction the outside arrows are pointing. From the two options below, select the one that has the middle arrow pointing in that direction. You will see GO FASTER if you do not respond fast enough.\nPress the Spacebar to repeat the practice trials.',
        font='Arial',
        pos=(0, 0.29), draggable=False, height=0.035, wrapWidth=1.35, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    prac_failed_instructions2_Flanker = visual.TextStim(win=win, name='prac_failed_instructions2_Flanker',
        text='To select the left option,\npress Q',
        font='Arial',
        pos=(-0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    prac_failed_instructions3_Flanker = visual.TextStim(win=win, name='prac_failed_instructions3_Flanker',
        text='To select the right option,\npress P',
        font='Arial',
        pos=(0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    prac_failed_instructions4_Flanker = visual.TextStim(win=win, name='prac_failed_instructions4_Flanker',
        text='Center arrow pointing left',
        font='Arial',
        pos=(-0.45, -0.12), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    prac_failed_instructions5_Flanker = visual.TextStim(win=win, name='prac_failed_instructions5_Flanker',
        text='Center arrow pointing right',
        font='Arial',
        pos=(0.45, -0.12), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    prac_failed_instructions6_Flanker = visual.TextStim(win=win, name='prac_failed_instructions6_Flanker',
        text='Outside arrows pointing right',
        font='Arial',
        pos=(0, 0.1), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    prac_failed_stim1_Flanker = visual.ImageStim(
        win=win,
        name='prac_failed_stim1_Flanker', 
        image='stim/FlankerRight_CenterLeft.png', mask=None, anchor='center',
        ori=0.0, pos=(0, -0.03), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    prac_failed_resp1_Flanker = visual.ImageStim(
        win=win,
        name='prac_failed_resp1_Flanker', 
        image='stim/FlankerRight_CenterLeft.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    prac_failed_resp2_Flanker = visual.ImageStim(
        win=win,
        name='prac_failed_resp2_Flanker', 
        image='stim/FlankerLeft_CenterRight.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-10.0)
    prac_failed_feedback1_Flanker = visual.ImageStim(
        win=win,
        name='prac_failed_feedback1_Flanker', 
        image='stim/Incorrect.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-11.0)
    prac_failed_feedback2_Flanker = visual.ImageStim(
        win=win,
        name='prac_failed_feedback2_Flanker', 
        image='stim/Correct.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-12.0)
    prac_failed_key_Flanker = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "prac_passed_Flanker" ---
    crit_instructions1_Flanker = visual.TextStim(win=win, name='crit_instructions1_Flanker',
        text='Now you are ready to begin the critical trials. \nPlease review the instructions one more time.\nYou will have 120 seconds to earn as many points as possible. Look at the direction the outside arrows are pointing. From the two options below, select the one that has the middle arrow pointing in that direction.  Press the Spacebar to begin.',
        font='Arial',
        pos=(0, 0.3), draggable=False, height=0.035, wrapWidth=1.35, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    crit_instructions2_Flanker = visual.TextStim(win=win, name='crit_instructions2_Flanker',
        text='To select this option,\npress Q',
        font='Arial',
        pos=(-0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    crit_instructions3_Flanker = visual.TextStim(win=win, name='crit_instructions3_Flanker',
        text='To select this option,\npress P',
        font='Arial',
        pos=(0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    crit_instructions4_Flanker = visual.TextStim(win=win, name='crit_instructions4_Flanker',
        text='Center arrow pointing right',
        font='Arial',
        pos=(-0.45, -0.12), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    crit_instructions5_Flanker = visual.TextStim(win=win, name='crit_instructions5_Flanker',
        text='Center arrow pointing left',
        font='Arial',
        pos=(0.45, -0.12), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    crit_instructions6_Flanker = visual.TextStim(win=win, name='crit_instructions6_Flanker',
        text='Outside arrows pointing left',
        font='Arial',
        pos=(0, 0.1), draggable=False, height=0.035, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    crit_example_stim1_Flanker = visual.ImageStim(
        win=win,
        name='crit_example_stim1_Flanker', 
        image='stim/FlankerLeft_CenterRight.png', mask=None, anchor='center',
        ori=0.0, pos=(0, -0.03), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    crit_example_resp1_Flanker = visual.ImageStim(
        win=win,
        name='crit_example_resp1_Flanker', 
        image='stim/FlankerLeft_CenterRight.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    crit_example_resp2_Flanker = visual.ImageStim(
        win=win,
        name='crit_example_resp2_Flanker', 
        image='stim/FlankerRight_CenterLeft.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    crit_example_feedback1_Flanker = visual.ImageStim(
        win=win,
        name='crit_example_feedback1_Flanker', 
        image='stim/Incorrect.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-10.0)
    crit_example_feedback2_Flanker = visual.ImageStim(
        win=win,
        name='crit_example_feedback2_Flanker', 
        image='stim/Correct.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.045), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-11.0)
    begin_crit_Flanker = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "crit_countdown_Flanker" ---
    critCount3_Flanker = visual.TextStim(win=win, name='critCount3_Flanker',
        text='3',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    critCount2_Flanker = visual.TextStim(win=win, name='critCount2_Flanker',
        text='2',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    critCount1_Flanker = visual.TextStim(win=win, name='critCount1_Flanker',
        text='1',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    critCount_heading_Flanker = visual.TextStim(win=win, name='critCount_heading_Flanker',
        text='Critical Trials',
        font='Arial',
        pos=(0, 0.35), draggable=False, height=0.06, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    
    # --- Initialize components for Routine "crit_trials_Flanker" ---
    crit_stim_image_Flanker = visual.ImageStim(
        win=win,
        name='crit_stim_image_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    crit_resp1_image_Flanker = visual.ImageStim(
        win=win,
        name='crit_resp1_image_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    crit_resp2_image_Flanker = visual.ImageStim(
        win=win,
        name='crit_resp2_image_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    crit_resp_Flanker = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    crit_score_heading_Flanker = visual.TextStim(win=win, name='crit_score_heading_Flanker',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    crit_score_value_Flanker = visual.TextStim(win=win, name='crit_score_value_Flanker',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    crit_time_remaining1_Flanker = visual.Progress(
        win, name='crit_time_remaining1_Flanker',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-8
    )
    
    # --- Initialize components for Routine "crit_feedback_Flanker" ---
    crit_stim_feedback_Flanker = visual.ImageStim(
        win=win,
        name='crit_stim_feedback_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0, 0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    crit_resp1_feedback_Flanker = visual.ImageStim(
        win=win,
        name='crit_resp1_feedback_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    crit_resp2_feedback_Flanker = visual.ImageStim(
        win=win,
        name='crit_resp2_feedback_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    crit_feedback_text1_Flanker = visual.TextStim(win=win, name='crit_feedback_text1_Flanker',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-5.0);
    crit_feedback_text2_Flanker = visual.TextStim(win=win, name='crit_feedback_text2_Flanker',
        text='',
        font='Arial',
        pos=(0, -0.1), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    crit_feedback1_Flanker = visual.ImageStim(
        win=win,
        name='crit_feedback1_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, 0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    crit_feedback2_Flanker = visual.ImageStim(
        win=win,
        name='crit_feedback2_Flanker', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, 0.0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    crit_score_heading2_Flanker = visual.TextStim(win=win, name='crit_score_heading2_Flanker',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-9.0);
    crit_score_value2_Flanker = visual.TextStim(win=win, name='crit_score_value2_Flanker',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-10.0);
    crit_time_remaining2_Flanker = visual.Progress(
        win, name='crit_time_remaining2_Flanker',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-11
    )
    
    # --- Initialize components for Routine "finished_Flanker" ---
    finished_text_Flanker = visual.TextStim(win=win, name='finished_text_Flanker',
        text='You have finished the second game!',
        font='Arial',
        pos=(0, 0.25), draggable=False, height=0.06, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    finished_text2_Flanker = visual.TextStim(win=win, name='finished_text2_Flanker',
        text='Press the Spacebar when you are ready to continue to the next game.',
        font='Arial',
        pos=(0, 0.15), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    final_score_Flanker = visual.TextStim(win=win, name='final_score_Flanker',
        text='Final Score:',
        font='Arial',
        pos=(0, 0.05), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    final_score_vlaue_Flanker = visual.TextStim(win=win, name='final_score_vlaue_Flanker',
        text='',
        font='Arial',
        pos=(0, -0.02), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    begin_Simon = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "prac_instructions_Simon" ---
    prac_instructions1_Simon = visual.TextStim(win=win, name='prac_instructions1_Simon',
        text='An arrow will appear on the left or right side of the screen. From the two options below, select the one that says which direction the arrow is pointing. You will start with 30 seconds of practice trials. A minimum score of 5 is needed to unlock the critical trials. Try to respond quickly. You will see GO FASTER if you do not respond fast enough.\nPress the Spacebar to begin the practice trials.',
        font='Arial',
        pos=(0, 0.29), draggable=False, height=0.035, wrapWidth=1.35, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    prac_instructions2_Simon = visual.TextStim(win=win, name='prac_instructions2_Simon',
        text='To select this option,\npress Q',
        font='Arial',
        pos=(-0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    prac_instructions3_Simon = visual.TextStim(win=win, name='prac_instructions3_Simon',
        text='To select this option,\npress P',
        font='Arial',
        pos=(0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    prac_instructions4_Simon = visual.TextStim(win=win, name='prac_instructions4_Simon',
        text='Arrow pointing\nright',
        font='Arial',
        pos=(-0.7, 0.14), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    prac_example_stim1_Simon = visual.ImageStim(
        win=win,
        name='prac_example_stim1_Simon', 
        image='stim/Right_Arrow.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    prac_example_stim2_Simon = visual.ImageStim(
        win=win,
        name='prac_example_stim2_Simon', 
        image='stim/Blank.png', mask=None, anchor='center',
        ori=0.0, pos=(0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-5.0)
    prac_example_resp1_Simon = visual.ImageStim(
        win=win,
        name='prac_example_resp1_Simon', 
        image='stim/Right.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-6.0)
    prac_example_resp2_Simon = visual.ImageStim(
        win=win,
        name='prac_example_resp2_Simon', 
        image='stim/Left.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    prac_example_feedback1_Simon = visual.ImageStim(
        win=win,
        name='prac_example_feedback1_Simon', 
        image='stim/Correct.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.07), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    prac_example_feedback2_Simon = visual.ImageStim(
        win=win,
        name='prac_example_feedback2_Simon', 
        image='stim/Incorrect.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.07), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    begin_prac_Simon = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "prac_countdown_Simon" ---
    pracCount3_Simon = visual.TextStim(win=win, name='pracCount3_Simon',
        text='3',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    pracCount2_Simon = visual.TextStim(win=win, name='pracCount2_Simon',
        text='2',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    pracCount1_Simon = visual.TextStim(win=win, name='pracCount1_Simon',
        text='1',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    pracCount_heading_Simon = visual.TextStim(win=win, name='pracCount_heading_Simon',
        text='Practice Trials',
        font='Arial',
        pos=(0, 0.35), draggable=False, height=0.06, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    
    # --- Initialize components for Routine "prac_trials_Simon" ---
    prac_stim1_Simon = visual.ImageStim(
        win=win,
        name='prac_stim1_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    prac_stim2_Simon = visual.ImageStim(
        win=win,
        name='prac_stim2_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    prac_resp1_Simon = visual.ImageStim(
        win=win,
        name='prac_resp1_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    prac_resp2_Simon = visual.ImageStim(
        win=win,
        name='prac_resp2_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    prac_resp_Simon = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    prac_score_heading_Simon = visual.TextStim(win=win, name='prac_score_heading_Simon',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    prac_score_value_Simon = visual.TextStim(win=win, name='prac_score_value_Simon',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    prac_time_remaining1_Simon = visual.Progress(
        win, name='prac_time_remaining1_Simon',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-8
    )
    
    # --- Initialize components for Routine "tooSlow_Simon" ---
    go_faster_Simon = visual.TextStim(win=win, name='go_faster_Simon',
        text='GO FASTER',
        font='Arial',
        pos=(0, 0.05), draggable=False, height=0.07, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    timeOut_score_Simon = visual.TextStim(win=win, name='timeOut_score_Simon',
        text='Score -1',
        font='Arial',
        pos=(0, -0.05), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    prac_time_remaining2_Simon = visual.Progress(
        win, name='prac_time_remaining2_Simon',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-3
    )
    prac_score_heading2_Simon = visual.TextStim(win=win, name='prac_score_heading2_Simon',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    prac_score_value2_Simon = visual.TextStim(win=win, name='prac_score_value2_Simon',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    
    # --- Initialize components for Routine "prac_feedback_Simon" ---
    prac_stim1_feedback_Simon = visual.ImageStim(
        win=win,
        name='prac_stim1_feedback_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    prac_stim2_feedback_Simon = visual.ImageStim(
        win=win,
        name='prac_stim2_feedback_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    prac_resp1_feedback_Simon = visual.ImageStim(
        win=win,
        name='prac_resp1_feedback_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    prac_resp2_feedback_Simon = visual.ImageStim(
        win=win,
        name='prac_resp2_feedback_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    prac_feedback_text_Simon = visual.TextStim(win=win, name='prac_feedback_text_Simon',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    prac_feedback_text2_Simon = visual.TextStim(win=win, name='prac_feedback_text2_Simon',
        text='',
        font='Arial',
        pos=(0, -0.1), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    prac_feedback1_Simon = visual.ImageStim(
        win=win,
        name='prac_feedback1_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, 0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    prac_feedback2_Simon = visual.ImageStim(
        win=win,
        name='prac_feedback2_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, 0.0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    prac_score_heading3_Simon = visual.TextStim(win=win, name='prac_score_heading3_Simon',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-10.0);
    prac_score_value3_Simon = visual.TextStim(win=win, name='prac_score_value3_Simon',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-11.0);
    prac_time_remaining3_Simon = visual.Progress(
        win, name='prac_time_remaining3_Simon',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-12
    )
    
    # --- Initialize components for Routine "pass_or_fail_Simon" ---
    
    # --- Initialize components for Routine "prac_failed_Simon" ---
    prac_failed_instructions1_Simon = visual.TextStim(win=win, name='prac_failed_instructions1_Simon',
        text='You did not reach the minimum score of 5 to unlock the critical trials. \nPlease review the instructions again.\nAn arrow will appear on the left or right side of the screen. From the two options below, select the one that says which direction the arrow is pointing. Try to respond quickly. You will see GO FASTER if you do not respond fast enough.\nPress the Spacebar to repeat the practice trials.',
        font='Arial',
        pos=(0, 0.29), draggable=False, height=0.035, wrapWidth=1.35, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    prac_failed_instructions2_Simon = visual.TextStim(win=win, name='prac_failed_instructions2_Simon',
        text='To select the left option,\npress Q',
        font='Arial',
        pos=(-0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    prac_failed_instructions3_Simon = visual.TextStim(win=win, name='prac_failed_instructions3_Simon',
        text='To select the right option,\npress P',
        font='Arial',
        pos=(0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    prac_failed_instructions4_Simon = visual.TextStim(win=win, name='prac_failed_instructions4_Simon',
        text='Arrow pointing\nleft',
        font='Arial',
        pos=(0.7, 0.14), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-4.0);
    prac_failed_stim1_Simon = visual.ImageStim(
        win=win,
        name='prac_failed_stim1_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-5.0)
    prac_failed_stim2_Simon = visual.ImageStim(
        win=win,
        name='prac_failed_stim2_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-6.0)
    prac_failed_resp1_Simon = visual.ImageStim(
        win=win,
        name='prac_failed_resp1_Simon', 
        image='stim/Right.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    prac_failed_resp2_Simon = visual.ImageStim(
        win=win,
        name='prac_failed_resp2_Simon', 
        image='stim/Left.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    prac_failed_feedback1_Simon = visual.ImageStim(
        win=win,
        name='prac_failed_feedback1_Simon', 
        image='stim/Incorrect.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.07), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    prac_failed_feedback2_Simon = visual.ImageStim(
        win=win,
        name='prac_failed_feedback2_Simon', 
        image='stim/Correct.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.07), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-10.0)
    prac_failed_key_Simon = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "prac_passed_Simon" ---
    crit_instructions1_Simon = visual.TextStim(win=win, name='crit_instructions1_Simon',
        text='Now you are ready to begin the critical trials.\nPlease review the instructions one more time.\nYou will have 120 seconds to earn as many points as possible. An arrow will appear on the left or right side of the screen. From the two options below, select the one that says which direction the arrow is pointing.\nPress the Spacebar to begin the critical trials.',
        font='Arial',
        pos=(0, 0.29), draggable=False, height=0.035, wrapWidth=1.35, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    crit_instructions2_Simon = visual.TextStim(win=win, name='crit_instructions2_Simon',
        text='To select this option,\npress Q',
        font='Arial',
        pos=(-0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    crit_instructions3_Simon = visual.TextStim(win=win, name='crit_instructions3_Simon',
        text='To select this option,\npress P',
        font='Arial',
        pos=(0.45, -0.4), draggable=False, height=0.04, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    crit_instructions4_Simon = visual.TextStim(win=win, name='crit_instructions4_Simon',
        text='Arrow pointing\nright',
        font='Arial',
        pos=(-0.7, 0.14), draggable=False, height=0.03, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    crit_example_stim1_Simon = visual.ImageStim(
        win=win,
        name='crit_example_stim1_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    crit_example_stim2_Simon = visual.ImageStim(
        win=win,
        name='crit_example_stim2_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-5.0)
    crit_example_resp1_Simon = visual.ImageStim(
        win=win,
        name='crit_example_resp1_Simon', 
        image='stim/Left.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-6.0)
    crit_example_resp2_Simon = visual.ImageStim(
        win=win,
        name='crit_example_resp2_Simon', 
        image='stim/Right.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.25), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-7.0)
    crit_example_feedback1_Simon = visual.ImageStim(
        win=win,
        name='crit_example_feedback1_Simon', 
        image='stim/Incorrect.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.07), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    crit_example_feedback2_Simon = visual.ImageStim(
        win=win,
        name='crit_example_feedback2_Simon', 
        image='stim/Correct.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.07), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    begin_crit_Simon = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "crit_countdown_Simon" ---
    critCount3_Simon = visual.TextStim(win=win, name='critCount3_Simon',
        text='3',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    critCount2_Simon = visual.TextStim(win=win, name='critCount2_Simon',
        text='2',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    critCount1_Simon = visual.TextStim(win=win, name='critCount1_Simon',
        text='1',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    critCount_heading_Simon = visual.TextStim(win=win, name='critCount_heading_Simon',
        text='Critical Trials',
        font='Arial',
        pos=(0, 0.35), draggable=False, height=0.06, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    
    # --- Initialize components for Routine "crit_trials_Simon" ---
    crit_stim1_Simon = visual.ImageStim(
        win=win,
        name='crit_stim1_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    crit_stim2_Simon = visual.ImageStim(
        win=win,
        name='crit_stim2_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    crit_resp1_Simon = visual.ImageStim(
        win=win,
        name='crit_resp1_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    crit_resp2_Simon = visual.ImageStim(
        win=win,
        name='crit_resp2_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    crit_resp_Simon = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    crit_score_heading_Simon = visual.TextStim(win=win, name='crit_score_heading_Simon',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    crit_score_value_Simon = visual.TextStim(win=win, name='crit_score_value_Simon',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    crit_time_remaining1_Simon = visual.Progress(
        win, name='crit_time_remaining1_Simon',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-8
    )
    
    # --- Initialize components for Routine "crit_feedback_Simon" ---
    crit_stim1_feedback_Simon = visual.ImageStim(
        win=win,
        name='crit_stim1_feedback_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-1.0)
    crit_stim2_feedback_Simon = visual.ImageStim(
        win=win,
        name='crit_stim2_feedback_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.7, 0.03), draggable=False, size=(0.13, 0.13),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-2.0)
    crit_resp1_feedback_Simon = visual.ImageStim(
        win=win,
        name='crit_resp1_feedback_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-3.0)
    crit_resp2_feedback_Simon = visual.ImageStim(
        win=win,
        name='crit_resp2_feedback_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, -0.2), draggable=False, size=(0.3, 0.2),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-4.0)
    crit_feedback_text_Simon = visual.TextStim(win=win, name='crit_feedback_text_Simon',
        text='',
        font='Arial',
        pos=(0, 0), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-6.0);
    crit_feedback_text2_Simon = visual.TextStim(win=win, name='crit_feedback_text2_Simon',
        text='',
        font='Arial',
        pos=(0, -0.1), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-7.0);
    crit_feedback1_Simon = visual.ImageStim(
        win=win,
        name='crit_feedback1_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(-0.45, 0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-8.0)
    crit_feedback2_Simon = visual.ImageStim(
        win=win,
        name='crit_feedback2_Simon', 
        image='default.png', mask=None, anchor='center',
        ori=0.0, pos=(0.45, 0.0), draggable=False, size=(0.1, 0.1),
        color=[1,1,1], colorSpace='rgb', opacity=None,
        flipHoriz=False, flipVert=False,
        texRes=128.0, interpolate=True, depth=-9.0)
    crit_score_heading2_Simon = visual.TextStim(win=win, name='crit_score_heading2_Simon',
        text='Score:',
        font='Arial',
        pos=(0.62, 0.42), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-10.0);
    crit_score_value2_Simon = visual.TextStim(win=win, name='crit_score_value2_Simon',
        text='',
        font='Arial',
        pos=(0.62, 0.35), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-11.0);
    crit_time_remaining2_Simon = visual.Progress(
        win, name='crit_time_remaining2_Simon',
        progress=0.0,
        pos=(-0.73, 0.42), size=(1.2, 0.05), anchor='top-left', units='height',
        barColor='white', backColor=None, borderColor='white', colorSpace='rgb',
        lineWidth=4.0, opacity=1.0, ori=0.0,
        depth=-12
    )
    
    # --- Initialize components for Routine "finished_Simon" ---
    finished_text_Simon = visual.TextStim(win=win, name='finished_text_Simon',
        text='You have finished the last game!',
        font='Arial',
        pos=(0, 0.25), draggable=False, height=0.06, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=0.0);
    finished_text2_Simon = visual.TextStim(win=win, name='finished_text2_Simon',
        text='The task will close automatically.',
        font='Arial',
        pos=(0, 0.15), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-1.0);
    final_score_Simon = visual.TextStim(win=win, name='final_score_Simon',
        text='Final Score:',
        font='Arial',
        pos=(0, 0.05), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-2.0);
    final_score_vlaue_Simon = visual.TextStim(win=win, name='final_score_vlaue_Simon',
        text='',
        font='Arial',
        pos=(0, -0.02), draggable=False, height=0.05, wrapWidth=None, ori=0.0, 
        color='white', colorSpace='rgb', opacity=None, 
        languageStyle='LTR',
        depth=-3.0);
    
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
    
    # set up handler to look after randomisation of conditions etc
    prac_repeat_Stroop = data.TrialHandler2(
        name='prac_repeat_Stroop',
        nReps=999.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(prac_repeat_Stroop)  # add the loop to the experiment
    thisPrac_repeat_Stroop = prac_repeat_Stroop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisPrac_repeat_Stroop.rgb)
    if thisPrac_repeat_Stroop != None:
        for paramName in thisPrac_repeat_Stroop:
            globals()[paramName] = thisPrac_repeat_Stroop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisPrac_repeat_Stroop in prac_repeat_Stroop:
        prac_repeat_Stroop.status = STARTED
        if hasattr(thisPrac_repeat_Stroop, 'status'):
            thisPrac_repeat_Stroop.status = STARTED
        currentLoop = prac_repeat_Stroop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisPrac_repeat_Stroop.rgb)
        if thisPrac_repeat_Stroop != None:
            for paramName in thisPrac_repeat_Stroop:
                globals()[paramName] = thisPrac_repeat_Stroop[paramName]
        
        # --- Prepare to start Routine "prac_countdown_Stroop" ---
        # create an object to store info about Routine prac_countdown_Stroop
        prac_countdown_Stroop = data.Routine(
            name='prac_countdown_Stroop',
            components=[pracCount3_Stroop, pracCount2_Stroop, pracCount1_Stroop, pracCount_heading_Stroop],
        )
        prac_countdown_Stroop.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from skipCode2_Stroop
        if skipStroop == True:
            prac_repeat_Stroop.finished = True
            continueRoutine = False
        # Run 'Begin Routine' code from TrackPracReps_Stroop
        PracRepeats += 1
        
        # store start times for prac_countdown_Stroop
        prac_countdown_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        prac_countdown_Stroop.tStart = globalClock.getTime(format='float')
        prac_countdown_Stroop.status = STARTED
        prac_countdown_Stroop.maxDuration = None
        # keep track of which components have finished
        prac_countdown_StroopComponents = prac_countdown_Stroop.components
        for thisComponent in prac_countdown_Stroop.components:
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
        
        # --- Run Routine "prac_countdown_Stroop" ---
        thisExp.currentRoutine = prac_countdown_Stroop
        prac_countdown_Stroop.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 3.0:
            # if trial has changed, end Routine now
            if hasattr(thisPrac_repeat_Stroop, 'status') and thisPrac_repeat_Stroop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *pracCount3_Stroop* updates
            
            # if pracCount3_Stroop is starting this frame...
            if pracCount3_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                pracCount3_Stroop.frameNStart = frameN  # exact frame index
                pracCount3_Stroop.tStart = t  # local t and not account for scr refresh
                pracCount3_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount3_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount3_Stroop.status = STARTED
                pracCount3_Stroop.setAutoDraw(True)
            
            # if pracCount3_Stroop is active this frame...
            if pracCount3_Stroop.status == STARTED:
                # update params
                pass
            
            # if pracCount3_Stroop is stopping this frame...
            if pracCount3_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount3_Stroop.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount3_Stroop.tStop = t  # not accounting for scr refresh
                    pracCount3_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount3_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount3_Stroop.status = FINISHED
                    pracCount3_Stroop.setAutoDraw(False)
            
            # *pracCount2_Stroop* updates
            
            # if pracCount2_Stroop is starting this frame...
            if pracCount2_Stroop.status == NOT_STARTED and t >= 1.0-frameTolerance:
                # keep track of start time/frame for later
                pracCount2_Stroop.frameNStart = frameN  # exact frame index
                pracCount2_Stroop.tStart = t  # local t and not account for scr refresh
                pracCount2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount2_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount2_Stroop.status = STARTED
                pracCount2_Stroop.setAutoDraw(True)
            
            # if pracCount2_Stroop is active this frame...
            if pracCount2_Stroop.status == STARTED:
                # update params
                pass
            
            # if pracCount2_Stroop is stopping this frame...
            if pracCount2_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount2_Stroop.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount2_Stroop.tStop = t  # not accounting for scr refresh
                    pracCount2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount2_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount2_Stroop.status = FINISHED
                    pracCount2_Stroop.setAutoDraw(False)
            
            # *pracCount1_Stroop* updates
            
            # if pracCount1_Stroop is starting this frame...
            if pracCount1_Stroop.status == NOT_STARTED and t >= 2-frameTolerance:
                # keep track of start time/frame for later
                pracCount1_Stroop.frameNStart = frameN  # exact frame index
                pracCount1_Stroop.tStart = t  # local t and not account for scr refresh
                pracCount1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount1_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount1_Stroop.status = STARTED
                pracCount1_Stroop.setAutoDraw(True)
            
            # if pracCount1_Stroop is active this frame...
            if pracCount1_Stroop.status == STARTED:
                # update params
                pass
            
            # if pracCount1_Stroop is stopping this frame...
            if pracCount1_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount1_Stroop.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount1_Stroop.tStop = t  # not accounting for scr refresh
                    pracCount1_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount1_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount1_Stroop.status = FINISHED
                    pracCount1_Stroop.setAutoDraw(False)
            
            # *pracCount_heading_Stroop* updates
            
            # if pracCount_heading_Stroop is starting this frame...
            if pracCount_heading_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                pracCount_heading_Stroop.frameNStart = frameN  # exact frame index
                pracCount_heading_Stroop.tStart = t  # local t and not account for scr refresh
                pracCount_heading_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount_heading_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount_heading_Stroop.status = STARTED
                pracCount_heading_Stroop.setAutoDraw(True)
            
            # if pracCount_heading_Stroop is active this frame...
            if pracCount_heading_Stroop.status == STARTED:
                # update params
                pass
            
            # if pracCount_heading_Stroop is stopping this frame...
            if pracCount_heading_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount_heading_Stroop.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount_heading_Stroop.tStop = t  # not accounting for scr refresh
                    pracCount_heading_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount_heading_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount_heading_Stroop.status = FINISHED
                    pracCount_heading_Stroop.setAutoDraw(False)
            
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
                    currentRoutine=prac_countdown_Stroop,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                prac_countdown_Stroop.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if prac_countdown_Stroop.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in prac_countdown_Stroop.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "prac_countdown_Stroop" ---
        for thisComponent in prac_countdown_Stroop.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for prac_countdown_Stroop
        prac_countdown_Stroop.tStop = globalClock.getTime(format='float')
        prac_countdown_Stroop.tStopRefresh = tThisFlipGlobal
        # Run 'End Routine' code from trialClock_Stroop
        trialClock.reset()
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if prac_countdown_Stroop.maxDurationReached:
            routineTimer.addTime(-prac_countdown_Stroop.maxDuration)
        elif prac_countdown_Stroop.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-3.000000)
        
        # set up handler to look after randomisation of conditions etc
        practice_loop_Stroop = data.TrialHandler2(
            name='practice_loop_Stroop',
            nReps=999.0, 
            method='random', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=data.importConditions('stim/stim_sheet_Stroop.xlsx'), 
            seed=None, 
            isTrials=True, 
        )
        thisExp.addLoop(practice_loop_Stroop)  # add the loop to the experiment
        thisPractice_loop_Stroop = practice_loop_Stroop.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisPractice_loop_Stroop.rgb)
        if thisPractice_loop_Stroop != None:
            for paramName in thisPractice_loop_Stroop:
                globals()[paramName] = thisPractice_loop_Stroop[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisPractice_loop_Stroop in practice_loop_Stroop:
            practice_loop_Stroop.status = STARTED
            if hasattr(thisPractice_loop_Stroop, 'status'):
                thisPractice_loop_Stroop.status = STARTED
            currentLoop = practice_loop_Stroop
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisPractice_loop_Stroop.rgb)
            if thisPractice_loop_Stroop != None:
                for paramName in thisPractice_loop_Stroop:
                    globals()[paramName] = thisPractice_loop_Stroop[paramName]
            
            # --- Prepare to start Routine "prac_trials_Stroop" ---
            # create an object to store info about Routine prac_trials_Stroop
            prac_trials_Stroop = data.Routine(
                name='prac_trials_Stroop',
                components=[prac_stim_Stroop, prac_resp1_Stroop, prac_resp2_Stroop, prac_resp_Stroop, prac_score_heading_Stroop, prac_score_value_Stroop, prac_time_remaining1_Stroop],
            )
            prac_trials_Stroop.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from skipCode3_Stroop
            if skipStroop == True:
                practice_loop_Stroop.finished = True
                continueRoutine = False
            prac_stim_Stroop.setImage(stim)
            prac_resp1_Stroop.setImage(resp1)
            prac_resp2_Stroop.setImage(resp2)
            # create starting attributes for prac_resp_Stroop
            prac_resp_Stroop.keys = []
            prac_resp_Stroop.rt = []
            _prac_resp_Stroop_allKeys = []
            prac_score_value_Stroop.setText(score)
            # Run 'Begin Routine' code from time_out_code_Stroop
            time_out = 0
            # store start times for prac_trials_Stroop
            prac_trials_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            prac_trials_Stroop.tStart = globalClock.getTime(format='float')
            prac_trials_Stroop.status = STARTED
            prac_trials_Stroop.maxDuration = prac_timeLimit
            # keep track of which components have finished
            prac_trials_StroopComponents = prac_trials_Stroop.components
            for thisComponent in prac_trials_Stroop.components:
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
            
            # --- Run Routine "prac_trials_Stroop" ---
            thisExp.currentRoutine = prac_trials_Stroop
            prac_trials_Stroop.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop_Stroop, 'status') and thisPractice_loop_Stroop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # is it time to end the Routine? (based on local clock)
                if tThisFlip > prac_trials_Stroop.maxDuration-frameTolerance:
                    prac_trials_Stroop.maxDurationReached = True
                    continueRoutine = False
                # Run 'Each Frame' code from prac_timer_Stroop
                if trialClock.getTime() > prac_time:
                    continueRoutine = False
                    practice_loop_Stroop.finished = True
                
                # Time progress bar
                timeRemaining = 1 - (trialClock.getTime() / prac_time)
                if timeRemaining < 0:
                    timeRemaining = 0
                
                # *prac_stim_Stroop* updates
                
                # if prac_stim_Stroop is starting this frame...
                if prac_stim_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_stim_Stroop.frameNStart = frameN  # exact frame index
                    prac_stim_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_stim_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_stim_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_stim_Stroop.status = STARTED
                    prac_stim_Stroop.setAutoDraw(True)
                
                # if prac_stim_Stroop is active this frame...
                if prac_stim_Stroop.status == STARTED:
                    # update params
                    pass
                
                # *prac_resp1_Stroop* updates
                
                # if prac_resp1_Stroop is starting this frame...
                if prac_resp1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp1_Stroop.frameNStart = frameN  # exact frame index
                    prac_resp1_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_resp1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp1_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp1_Stroop.status = STARTED
                    prac_resp1_Stroop.setAutoDraw(True)
                
                # if prac_resp1_Stroop is active this frame...
                if prac_resp1_Stroop.status == STARTED:
                    # update params
                    pass
                
                # *prac_resp2_Stroop* updates
                
                # if prac_resp2_Stroop is starting this frame...
                if prac_resp2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp2_Stroop.frameNStart = frameN  # exact frame index
                    prac_resp2_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_resp2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp2_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp2_Stroop.status = STARTED
                    prac_resp2_Stroop.setAutoDraw(True)
                
                # if prac_resp2_Stroop is active this frame...
                if prac_resp2_Stroop.status == STARTED:
                    # update params
                    pass
                
                # *prac_resp_Stroop* updates
                
                # if prac_resp_Stroop is starting this frame...
                if prac_resp_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp_Stroop.frameNStart = frameN  # exact frame index
                    prac_resp_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_resp_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp_Stroop.status = STARTED
                    # keyboard checking is just starting
                    prac_resp_Stroop.clock.reset()  # now t=0
                if prac_resp_Stroop.status == STARTED:
                    theseKeys = prac_resp_Stroop.getKeys(keyList=['q','p'], ignoreKeys=["escape"], waitRelease=False)
                    _prac_resp_Stroop_allKeys.extend(theseKeys)
                    if len(_prac_resp_Stroop_allKeys):
                        prac_resp_Stroop.keys = _prac_resp_Stroop_allKeys[-1].name  # just the last key pressed
                        prac_resp_Stroop.rt = _prac_resp_Stroop_allKeys[-1].rt
                        prac_resp_Stroop.duration = _prac_resp_Stroop_allKeys[-1].duration
                        # a response ends the routine
                        continueRoutine = False
                
                # *prac_score_heading_Stroop* updates
                
                # if prac_score_heading_Stroop is starting this frame...
                if prac_score_heading_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_heading_Stroop.frameNStart = frameN  # exact frame index
                    prac_score_heading_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_score_heading_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_heading_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_heading_Stroop.status = STARTED
                    prac_score_heading_Stroop.setAutoDraw(True)
                
                # if prac_score_heading_Stroop is active this frame...
                if prac_score_heading_Stroop.status == STARTED:
                    # update params
                    pass
                
                # *prac_score_value_Stroop* updates
                
                # if prac_score_value_Stroop is starting this frame...
                if prac_score_value_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_value_Stroop.frameNStart = frameN  # exact frame index
                    prac_score_value_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_score_value_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_value_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_value_Stroop.status = STARTED
                    prac_score_value_Stroop.setAutoDraw(True)
                
                # if prac_score_value_Stroop is active this frame...
                if prac_score_value_Stroop.status == STARTED:
                    # update params
                    pass
                
                # *prac_time_remaining1_Stroop* updates
                
                # if prac_time_remaining1_Stroop is starting this frame...
                if prac_time_remaining1_Stroop.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_time_remaining1_Stroop.frameNStart = frameN  # exact frame index
                    prac_time_remaining1_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_time_remaining1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_time_remaining1_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_time_remaining1_Stroop.status = STARTED
                    prac_time_remaining1_Stroop.setAutoDraw(True)
                
                # if prac_time_remaining1_Stroop is active this frame...
                if prac_time_remaining1_Stroop.status == STARTED:
                    # update params
                    prac_time_remaining1_Stroop.setProgress(timeRemaining, log=False)
                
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
                        currentRoutine=prac_trials_Stroop,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    prac_trials_Stroop.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if prac_trials_Stroop.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in prac_trials_Stroop.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "prac_trials_Stroop" ---
            for thisComponent in prac_trials_Stroop.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for prac_trials_Stroop
            prac_trials_Stroop.tStop = globalClock.getTime(format='float')
            prac_trials_Stroop.tStopRefresh = tThisFlipGlobal
            # Run 'End Routine' code from time_out_code_Stroop
            if not prac_resp_Stroop.keys:
                time_out = 1 #Timed out
            else:
                time_out = 0
            # the Routine "prac_trials_Stroop" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "tooSlow_Stroop" ---
            # create an object to store info about Routine tooSlow_Stroop
            tooSlow_Stroop = data.Routine(
                name='tooSlow_Stroop',
                components=[go_faster_Stroop, timeOut_score_Stroop, prac_time_remaining2_Stroop, prac_score_heading2_Stroop, prac_score_value2_Stroop],
            )
            tooSlow_Stroop.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from timeOut_score_data_Stroop
            RESP = prac_resp_Stroop.keys
            RT = prac_resp_Stroop.rt
            
            if trialClock.getTime() <= prac_time and time_out == 1:
                # Play SFX
                incorrect_sound.setVolume(1)
                incorrect_sound.play()
                # Set values
                ACC = 0
                score -= 1
                # Save data
                thisExp.addData("RESP",RESP)
                thisExp.addData("RT",RT)
                thisExp.addData("Timed Out", time_out)
                thisExp.addData("Score",score)
                thisExp.addData("ACC",ACC)
                thisExp.addData("PRACRIT","Prac")
                thisExp.addData("Task","Stroop")
            prac_score_value2_Stroop.setText(score)
            # store start times for tooSlow_Stroop
            tooSlow_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            tooSlow_Stroop.tStart = globalClock.getTime(format='float')
            tooSlow_Stroop.status = STARTED
            tooSlow_Stroop.maxDuration = None
            # skip Routine tooSlow_Stroop if its 'Skip if' condition is True
            tooSlow_Stroop.skipped = continueRoutine and not (time_out == 0)
            continueRoutine = tooSlow_Stroop.skipped
            # keep track of which components have finished
            tooSlow_StroopComponents = tooSlow_Stroop.components
            for thisComponent in tooSlow_Stroop.components:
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
            
            # --- Run Routine "tooSlow_Stroop" ---
            thisExp.currentRoutine = tooSlow_Stroop
            tooSlow_Stroop.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 1.0:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop_Stroop, 'status') and thisPractice_loop_Stroop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *go_faster_Stroop* updates
                
                # if go_faster_Stroop is starting this frame...
                if go_faster_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    go_faster_Stroop.frameNStart = frameN  # exact frame index
                    go_faster_Stroop.tStart = t  # local t and not account for scr refresh
                    go_faster_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(go_faster_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    go_faster_Stroop.status = STARTED
                    go_faster_Stroop.setAutoDraw(True)
                
                # if go_faster_Stroop is active this frame...
                if go_faster_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if go_faster_Stroop is stopping this frame...
                if go_faster_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > go_faster_Stroop.tStartRefresh + 1.0-frameTolerance:
                        # keep track of stop time/frame for later
                        go_faster_Stroop.tStop = t  # not accounting for scr refresh
                        go_faster_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        go_faster_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        go_faster_Stroop.status = FINISHED
                        go_faster_Stroop.setAutoDraw(False)
                
                # *timeOut_score_Stroop* updates
                
                # if timeOut_score_Stroop is starting this frame...
                if timeOut_score_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    timeOut_score_Stroop.frameNStart = frameN  # exact frame index
                    timeOut_score_Stroop.tStart = t  # local t and not account for scr refresh
                    timeOut_score_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(timeOut_score_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    timeOut_score_Stroop.status = STARTED
                    timeOut_score_Stroop.setAutoDraw(True)
                
                # if timeOut_score_Stroop is active this frame...
                if timeOut_score_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if timeOut_score_Stroop is stopping this frame...
                if timeOut_score_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > timeOut_score_Stroop.tStartRefresh + 1.0-frameTolerance:
                        # keep track of stop time/frame for later
                        timeOut_score_Stroop.tStop = t  # not accounting for scr refresh
                        timeOut_score_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        timeOut_score_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        timeOut_score_Stroop.status = FINISHED
                        timeOut_score_Stroop.setAutoDraw(False)
                # Run 'Each Frame' code from prac_timer2_Stroop
                if trialClock.getTime() > prac_time:
                    continueRoutine = False
                    practice_loop_Stroop.finished = True
                
                # Time progress bar
                timeRemaining = 1 - (trialClock.getTime() / prac_time)
                if timeRemaining < 0:
                    timeRemaining = 0
                
                # *prac_time_remaining2_Stroop* updates
                
                # if prac_time_remaining2_Stroop is starting this frame...
                if prac_time_remaining2_Stroop.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_time_remaining2_Stroop.frameNStart = frameN  # exact frame index
                    prac_time_remaining2_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_time_remaining2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_time_remaining2_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_time_remaining2_Stroop.status = STARTED
                    prac_time_remaining2_Stroop.setAutoDraw(True)
                
                # if prac_time_remaining2_Stroop is active this frame...
                if prac_time_remaining2_Stroop.status == STARTED:
                    # update params
                    prac_time_remaining2_Stroop.setProgress(timeRemaining, log=False)
                
                # if prac_time_remaining2_Stroop is stopping this frame...
                if prac_time_remaining2_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_time_remaining2_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_time_remaining2_Stroop.tStop = t  # not accounting for scr refresh
                        prac_time_remaining2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_time_remaining2_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_time_remaining2_Stroop.status = FINISHED
                        prac_time_remaining2_Stroop.setAutoDraw(False)
                
                # *prac_score_heading2_Stroop* updates
                
                # if prac_score_heading2_Stroop is starting this frame...
                if prac_score_heading2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_heading2_Stroop.frameNStart = frameN  # exact frame index
                    prac_score_heading2_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_score_heading2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_heading2_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_heading2_Stroop.status = STARTED
                    prac_score_heading2_Stroop.setAutoDraw(True)
                
                # if prac_score_heading2_Stroop is active this frame...
                if prac_score_heading2_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_heading2_Stroop is stopping this frame...
                if prac_score_heading2_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_heading2_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_heading2_Stroop.tStop = t  # not accounting for scr refresh
                        prac_score_heading2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_heading2_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_heading2_Stroop.status = FINISHED
                        prac_score_heading2_Stroop.setAutoDraw(False)
                
                # *prac_score_value2_Stroop* updates
                
                # if prac_score_value2_Stroop is starting this frame...
                if prac_score_value2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_value2_Stroop.frameNStart = frameN  # exact frame index
                    prac_score_value2_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_score_value2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_value2_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_value2_Stroop.status = STARTED
                    prac_score_value2_Stroop.setAutoDraw(True)
                
                # if prac_score_value2_Stroop is active this frame...
                if prac_score_value2_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_value2_Stroop is stopping this frame...
                if prac_score_value2_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_value2_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_value2_Stroop.tStop = t  # not accounting for scr refresh
                        prac_score_value2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_value2_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_value2_Stroop.status = FINISHED
                        prac_score_value2_Stroop.setAutoDraw(False)
                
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
                        currentRoutine=tooSlow_Stroop,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    tooSlow_Stroop.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if tooSlow_Stroop.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in tooSlow_Stroop.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "tooSlow_Stroop" ---
            for thisComponent in tooSlow_Stroop.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for tooSlow_Stroop
            tooSlow_Stroop.tStop = globalClock.getTime(format='float')
            tooSlow_Stroop.tStopRefresh = tThisFlipGlobal
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if tooSlow_Stroop.maxDurationReached:
                routineTimer.addTime(-tooSlow_Stroop.maxDuration)
            elif tooSlow_Stroop.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-1.000000)
            
            # --- Prepare to start Routine "prac_feedback_Stroop" ---
            # create an object to store info about Routine prac_feedback_Stroop
            prac_feedback_Stroop = data.Routine(
                name='prac_feedback_Stroop',
                components=[prac_stim_feedback_Stroop, prac_resp1_feedback_Stroop, prac_resp2_feedback_Stroop, prac_feedback_text_Stroop, prac_feedback_text2_Stroop, prac_feedback1_Stroop, prac_feedback2_Stroop, prac_score_heading3_Stroop, prac_score_value3_Stroop, prac_time_remaining3_Stroop],
            )
            prac_feedback_Stroop.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            prac_stim_feedback_Stroop.setImage(stim)
            prac_resp1_feedback_Stroop.setImage(resp1)
            prac_resp2_feedback_Stroop.setImage(resp2)
            # Run 'Begin Routine' code from prac_feedback_data_Stroop
            # Determine feedback
            RESP = prac_resp_Stroop.keys
            RT = prac_resp_Stroop.rt
            Trial += 1
            
            if trialClock.getTime() <= prac_time and time_out == 0:
                thisExp.addData("RESP",RESP)
                thisExp.addData("RT",RT)
                thisExp.addData("Timed Out", time_out)
                if RESP == CRESP:
                    ACC = 1
                    feedback_txt = "Correct!"
                    score += 1
                    score_feedback = "Score +1"
                    correct_sound.setVolume(1)
                    correct_sound.play()
                else:
                    ACC = 0
                    feedback_txt = "Incorrect!"
                    score -= 1
                    score_feedback = "Score -1"
                    incorrect_sound.setVolume(1)
                    incorrect_sound.play()
            
            if trialClock.getTime() <= prac_time:
                thisExp.addData("Trial",Trial)
            prac_feedback_text_Stroop.setText(feedback_txt)
            prac_feedback_text2_Stroop.setText(score_feedback)
            prac_feedback1_Stroop.setImage(feedback1)
            prac_feedback2_Stroop.setImage(feedback2)
            prac_score_value3_Stroop.setText(score)
            # store start times for prac_feedback_Stroop
            prac_feedback_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            prac_feedback_Stroop.tStart = globalClock.getTime(format='float')
            prac_feedback_Stroop.status = STARTED
            prac_feedback_Stroop.maxDuration = None
            # skip Routine prac_feedback_Stroop if its 'Skip if' condition is True
            prac_feedback_Stroop.skipped = continueRoutine and not (time_out == 1)
            continueRoutine = prac_feedback_Stroop.skipped
            # keep track of which components have finished
            prac_feedback_StroopComponents = prac_feedback_Stroop.components
            for thisComponent in prac_feedback_Stroop.components:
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
            
            # --- Run Routine "prac_feedback_Stroop" ---
            thisExp.currentRoutine = prac_feedback_Stroop
            prac_feedback_Stroop.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 1.0:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop_Stroop, 'status') and thisPractice_loop_Stroop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from prac_timer3_Stroop
                if trialClock.getTime() > prac_time:
                    continueRoutine = False
                    practice_loop_Stroop.finished = True
                
                # Time progress bar
                timeRemaining = 1 - (trialClock.getTime() / prac_time)
                if timeRemaining < 0:
                    timeRemaining = 0
                
                # *prac_stim_feedback_Stroop* updates
                
                # if prac_stim_feedback_Stroop is starting this frame...
                if prac_stim_feedback_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_stim_feedback_Stroop.frameNStart = frameN  # exact frame index
                    prac_stim_feedback_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_stim_feedback_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_stim_feedback_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_stim_feedback_Stroop.status = STARTED
                    prac_stim_feedback_Stroop.setAutoDraw(True)
                
                # if prac_stim_feedback_Stroop is active this frame...
                if prac_stim_feedback_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if prac_stim_feedback_Stroop is stopping this frame...
                if prac_stim_feedback_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_stim_feedback_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_stim_feedback_Stroop.tStop = t  # not accounting for scr refresh
                        prac_stim_feedback_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_stim_feedback_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_stim_feedback_Stroop.status = FINISHED
                        prac_stim_feedback_Stroop.setAutoDraw(False)
                
                # *prac_resp1_feedback_Stroop* updates
                
                # if prac_resp1_feedback_Stroop is starting this frame...
                if prac_resp1_feedback_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp1_feedback_Stroop.frameNStart = frameN  # exact frame index
                    prac_resp1_feedback_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_resp1_feedback_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp1_feedback_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp1_feedback_Stroop.status = STARTED
                    prac_resp1_feedback_Stroop.setAutoDraw(True)
                
                # if prac_resp1_feedback_Stroop is active this frame...
                if prac_resp1_feedback_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if prac_resp1_feedback_Stroop is stopping this frame...
                if prac_resp1_feedback_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_resp1_feedback_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_resp1_feedback_Stroop.tStop = t  # not accounting for scr refresh
                        prac_resp1_feedback_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_resp1_feedback_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_resp1_feedback_Stroop.status = FINISHED
                        prac_resp1_feedback_Stroop.setAutoDraw(False)
                
                # *prac_resp2_feedback_Stroop* updates
                
                # if prac_resp2_feedback_Stroop is starting this frame...
                if prac_resp2_feedback_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp2_feedback_Stroop.frameNStart = frameN  # exact frame index
                    prac_resp2_feedback_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_resp2_feedback_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp2_feedback_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp2_feedback_Stroop.status = STARTED
                    prac_resp2_feedback_Stroop.setAutoDraw(True)
                
                # if prac_resp2_feedback_Stroop is active this frame...
                if prac_resp2_feedback_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if prac_resp2_feedback_Stroop is stopping this frame...
                if prac_resp2_feedback_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_resp2_feedback_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_resp2_feedback_Stroop.tStop = t  # not accounting for scr refresh
                        prac_resp2_feedback_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_resp2_feedback_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_resp2_feedback_Stroop.status = FINISHED
                        prac_resp2_feedback_Stroop.setAutoDraw(False)
                
                # *prac_feedback_text_Stroop* updates
                
                # if prac_feedback_text_Stroop is starting this frame...
                if prac_feedback_text_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback_text_Stroop.frameNStart = frameN  # exact frame index
                    prac_feedback_text_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_feedback_text_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback_text_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback_text_Stroop.status = STARTED
                    prac_feedback_text_Stroop.setAutoDraw(True)
                
                # if prac_feedback_text_Stroop is active this frame...
                if prac_feedback_text_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback_text_Stroop is stopping this frame...
                if prac_feedback_text_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback_text_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback_text_Stroop.tStop = t  # not accounting for scr refresh
                        prac_feedback_text_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback_text_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback_text_Stroop.status = FINISHED
                        prac_feedback_text_Stroop.setAutoDraw(False)
                
                # *prac_feedback_text2_Stroop* updates
                
                # if prac_feedback_text2_Stroop is starting this frame...
                if prac_feedback_text2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback_text2_Stroop.frameNStart = frameN  # exact frame index
                    prac_feedback_text2_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_feedback_text2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback_text2_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback_text2_Stroop.status = STARTED
                    prac_feedback_text2_Stroop.setAutoDraw(True)
                
                # if prac_feedback_text2_Stroop is active this frame...
                if prac_feedback_text2_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback_text2_Stroop is stopping this frame...
                if prac_feedback_text2_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback_text2_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback_text2_Stroop.tStop = t  # not accounting for scr refresh
                        prac_feedback_text2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback_text2_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback_text2_Stroop.status = FINISHED
                        prac_feedback_text2_Stroop.setAutoDraw(False)
                
                # *prac_feedback1_Stroop* updates
                
                # if prac_feedback1_Stroop is starting this frame...
                if prac_feedback1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback1_Stroop.frameNStart = frameN  # exact frame index
                    prac_feedback1_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_feedback1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback1_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback1_Stroop.status = STARTED
                    prac_feedback1_Stroop.setAutoDraw(True)
                
                # if prac_feedback1_Stroop is active this frame...
                if prac_feedback1_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback1_Stroop is stopping this frame...
                if prac_feedback1_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback1_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback1_Stroop.tStop = t  # not accounting for scr refresh
                        prac_feedback1_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback1_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback1_Stroop.status = FINISHED
                        prac_feedback1_Stroop.setAutoDraw(False)
                
                # *prac_feedback2_Stroop* updates
                
                # if prac_feedback2_Stroop is starting this frame...
                if prac_feedback2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback2_Stroop.frameNStart = frameN  # exact frame index
                    prac_feedback2_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_feedback2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback2_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback2_Stroop.status = STARTED
                    prac_feedback2_Stroop.setAutoDraw(True)
                
                # if prac_feedback2_Stroop is active this frame...
                if prac_feedback2_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback2_Stroop is stopping this frame...
                if prac_feedback2_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback2_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback2_Stroop.tStop = t  # not accounting for scr refresh
                        prac_feedback2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback2_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback2_Stroop.status = FINISHED
                        prac_feedback2_Stroop.setAutoDraw(False)
                
                # *prac_score_heading3_Stroop* updates
                
                # if prac_score_heading3_Stroop is starting this frame...
                if prac_score_heading3_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_heading3_Stroop.frameNStart = frameN  # exact frame index
                    prac_score_heading3_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_score_heading3_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_heading3_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_heading3_Stroop.status = STARTED
                    prac_score_heading3_Stroop.setAutoDraw(True)
                
                # if prac_score_heading3_Stroop is active this frame...
                if prac_score_heading3_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_heading3_Stroop is stopping this frame...
                if prac_score_heading3_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_heading3_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_heading3_Stroop.tStop = t  # not accounting for scr refresh
                        prac_score_heading3_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_heading3_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_heading3_Stroop.status = FINISHED
                        prac_score_heading3_Stroop.setAutoDraw(False)
                
                # *prac_score_value3_Stroop* updates
                
                # if prac_score_value3_Stroop is starting this frame...
                if prac_score_value3_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_value3_Stroop.frameNStart = frameN  # exact frame index
                    prac_score_value3_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_score_value3_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_value3_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_value3_Stroop.status = STARTED
                    prac_score_value3_Stroop.setAutoDraw(True)
                
                # if prac_score_value3_Stroop is active this frame...
                if prac_score_value3_Stroop.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_value3_Stroop is stopping this frame...
                if prac_score_value3_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_value3_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_value3_Stroop.tStop = t  # not accounting for scr refresh
                        prac_score_value3_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_value3_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_value3_Stroop.status = FINISHED
                        prac_score_value3_Stroop.setAutoDraw(False)
                
                # *prac_time_remaining3_Stroop* updates
                
                # if prac_time_remaining3_Stroop is starting this frame...
                if prac_time_remaining3_Stroop.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_time_remaining3_Stroop.frameNStart = frameN  # exact frame index
                    prac_time_remaining3_Stroop.tStart = t  # local t and not account for scr refresh
                    prac_time_remaining3_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_time_remaining3_Stroop, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_time_remaining3_Stroop.status = STARTED
                    prac_time_remaining3_Stroop.setAutoDraw(True)
                
                # if prac_time_remaining3_Stroop is active this frame...
                if prac_time_remaining3_Stroop.status == STARTED:
                    # update params
                    prac_time_remaining3_Stroop.setProgress(timeRemaining, log=False)
                
                # if prac_time_remaining3_Stroop is stopping this frame...
                if prac_time_remaining3_Stroop.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_time_remaining3_Stroop.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_time_remaining3_Stroop.tStop = t  # not accounting for scr refresh
                        prac_time_remaining3_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_time_remaining3_Stroop.frameNStop = frameN  # exact frame index
                        # update status
                        prac_time_remaining3_Stroop.status = FINISHED
                        prac_time_remaining3_Stroop.setAutoDraw(False)
                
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
                        currentRoutine=prac_feedback_Stroop,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    prac_feedback_Stroop.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if prac_feedback_Stroop.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in prac_feedback_Stroop.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "prac_feedback_Stroop" ---
            for thisComponent in prac_feedback_Stroop.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for prac_feedback_Stroop
            prac_feedback_Stroop.tStop = globalClock.getTime(format='float')
            prac_feedback_Stroop.tStopRefresh = tThisFlipGlobal
            # Run 'End Routine' code from prac_feedback_data_Stroop
            #save data
            if trialClock.getTime() <= prac_time and time_out == 0:
                thisExp.addData("Score",score)
                thisExp.addData("ACC",ACC)
                thisExp.addData("PRACRIT","Prac")
                thisExp.addData("Task","Stroop")
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if prac_feedback_Stroop.maxDurationReached:
                routineTimer.addTime(-prac_feedback_Stroop.maxDuration)
            elif prac_feedback_Stroop.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-1.000000)
            # mark thisPractice_loop_Stroop as finished
            if hasattr(thisPractice_loop_Stroop, 'status'):
                thisPractice_loop_Stroop.status = FINISHED
            # if awaiting a pause, pause now
            if practice_loop_Stroop.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                practice_loop_Stroop.status = STARTED
            thisExp.nextEntry()
            
        # completed 999.0 repeats of 'practice_loop_Stroop'
        practice_loop_Stroop.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        # --- Prepare to start Routine "pass_or_fail_Stroop" ---
        # create an object to store info about Routine pass_or_fail_Stroop
        pass_or_fail_Stroop = data.Routine(
            name='pass_or_fail_Stroop',
            components=[],
        )
        pass_or_fail_Stroop.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from skipCode4_Stroop
        if skipStroop == True:
            continueRoutine = False
        # Run 'Begin Routine' code from pass_fail_Stroop
        if score >= prac_MinScore:
            pass_prac = 1
            prac_repeat_Stroop.finished = True
        else:
            pass_prac = 0
        # store start times for pass_or_fail_Stroop
        pass_or_fail_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        pass_or_fail_Stroop.tStart = globalClock.getTime(format='float')
        pass_or_fail_Stroop.status = STARTED
        pass_or_fail_Stroop.maxDuration = None
        # keep track of which components have finished
        pass_or_fail_StroopComponents = pass_or_fail_Stroop.components
        for thisComponent in pass_or_fail_Stroop.components:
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
        
        # --- Run Routine "pass_or_fail_Stroop" ---
        thisExp.currentRoutine = pass_or_fail_Stroop
        pass_or_fail_Stroop.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisPrac_repeat_Stroop, 'status') and thisPrac_repeat_Stroop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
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
                    currentRoutine=pass_or_fail_Stroop,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                pass_or_fail_Stroop.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if pass_or_fail_Stroop.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in pass_or_fail_Stroop.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "pass_or_fail_Stroop" ---
        for thisComponent in pass_or_fail_Stroop.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for pass_or_fail_Stroop
        pass_or_fail_Stroop.tStop = globalClock.getTime(format='float')
        pass_or_fail_Stroop.tStopRefresh = tThisFlipGlobal
        # the Routine "pass_or_fail_Stroop" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "prac_failed_Stroop" ---
        # create an object to store info about Routine prac_failed_Stroop
        prac_failed_Stroop = data.Routine(
            name='prac_failed_Stroop',
            components=[prac_failed_instructions1_Stroop, prac_failed_instructions2_Stroop, prac_failed_instructions3_Stroop, prac_failed_instructions4_Stroop, prac_failed_instructions5_Stroop, prac_failed_instructions6_Stroop, prac_failed_stim1_Stroop, prac_failed_resp1_Stroop, prac_failed_resp2_Stroop, prac_failed_feedback1_Stroop, prac_failed_feedback2_Stroop, prac_failed_key_Stroop],
        )
        prac_failed_Stroop.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from skipCode5_Stroop
        if skipStroop == True:
            continueRoutine = False
        # Run 'Begin Routine' code from reset_prac_loop_Stroop
        score = 0
        Trial = 0
        # create starting attributes for prac_failed_key_Stroop
        prac_failed_key_Stroop.keys = []
        prac_failed_key_Stroop.rt = []
        _prac_failed_key_Stroop_allKeys = []
        # store start times for prac_failed_Stroop
        prac_failed_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        prac_failed_Stroop.tStart = globalClock.getTime(format='float')
        prac_failed_Stroop.status = STARTED
        prac_failed_Stroop.maxDuration = None
        # skip Routine prac_failed_Stroop if its 'Skip if' condition is True
        prac_failed_Stroop.skipped = continueRoutine and not (pass_prac == 1)
        continueRoutine = prac_failed_Stroop.skipped
        # keep track of which components have finished
        prac_failed_StroopComponents = prac_failed_Stroop.components
        for thisComponent in prac_failed_Stroop.components:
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
        
        # --- Run Routine "prac_failed_Stroop" ---
        thisExp.currentRoutine = prac_failed_Stroop
        prac_failed_Stroop.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisPrac_repeat_Stroop, 'status') and thisPrac_repeat_Stroop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *prac_failed_instructions1_Stroop* updates
            
            # if prac_failed_instructions1_Stroop is starting this frame...
            if prac_failed_instructions1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions1_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_instructions1_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions1_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions1_Stroop.status = STARTED
                prac_failed_instructions1_Stroop.setAutoDraw(True)
            
            # if prac_failed_instructions1_Stroop is active this frame...
            if prac_failed_instructions1_Stroop.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions2_Stroop* updates
            
            # if prac_failed_instructions2_Stroop is starting this frame...
            if prac_failed_instructions2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions2_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_instructions2_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions2_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions2_Stroop.status = STARTED
                prac_failed_instructions2_Stroop.setAutoDraw(True)
            
            # if prac_failed_instructions2_Stroop is active this frame...
            if prac_failed_instructions2_Stroop.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions3_Stroop* updates
            
            # if prac_failed_instructions3_Stroop is starting this frame...
            if prac_failed_instructions3_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions3_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_instructions3_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions3_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions3_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions3_Stroop.status = STARTED
                prac_failed_instructions3_Stroop.setAutoDraw(True)
            
            # if prac_failed_instructions3_Stroop is active this frame...
            if prac_failed_instructions3_Stroop.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions4_Stroop* updates
            
            # if prac_failed_instructions4_Stroop is starting this frame...
            if prac_failed_instructions4_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions4_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_instructions4_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions4_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions4_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions4_Stroop.status = STARTED
                prac_failed_instructions4_Stroop.setAutoDraw(True)
            
            # if prac_failed_instructions4_Stroop is active this frame...
            if prac_failed_instructions4_Stroop.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions5_Stroop* updates
            
            # if prac_failed_instructions5_Stroop is starting this frame...
            if prac_failed_instructions5_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions5_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_instructions5_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions5_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions5_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions5_Stroop.status = STARTED
                prac_failed_instructions5_Stroop.setAutoDraw(True)
            
            # if prac_failed_instructions5_Stroop is active this frame...
            if prac_failed_instructions5_Stroop.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions6_Stroop* updates
            
            # if prac_failed_instructions6_Stroop is starting this frame...
            if prac_failed_instructions6_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions6_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_instructions6_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions6_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions6_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions6_Stroop.status = STARTED
                prac_failed_instructions6_Stroop.setAutoDraw(True)
            
            # if prac_failed_instructions6_Stroop is active this frame...
            if prac_failed_instructions6_Stroop.status == STARTED:
                # update params
                pass
            
            # *prac_failed_stim1_Stroop* updates
            
            # if prac_failed_stim1_Stroop is starting this frame...
            if prac_failed_stim1_Stroop.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_stim1_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_stim1_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_stim1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_stim1_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_stim1_Stroop.status = STARTED
                prac_failed_stim1_Stroop.setAutoDraw(True)
            
            # if prac_failed_stim1_Stroop is active this frame...
            if prac_failed_stim1_Stroop.status == STARTED:
                # update params
                pass
            
            # *prac_failed_resp1_Stroop* updates
            
            # if prac_failed_resp1_Stroop is starting this frame...
            if prac_failed_resp1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_resp1_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_resp1_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_resp1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_resp1_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_resp1_Stroop.status = STARTED
                prac_failed_resp1_Stroop.setAutoDraw(True)
            
            # if prac_failed_resp1_Stroop is active this frame...
            if prac_failed_resp1_Stroop.status == STARTED:
                # update params
                pass
            
            # *prac_failed_resp2_Stroop* updates
            
            # if prac_failed_resp2_Stroop is starting this frame...
            if prac_failed_resp2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_resp2_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_resp2_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_resp2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_resp2_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_resp2_Stroop.status = STARTED
                prac_failed_resp2_Stroop.setAutoDraw(True)
            
            # if prac_failed_resp2_Stroop is active this frame...
            if prac_failed_resp2_Stroop.status == STARTED:
                # update params
                pass
            
            # *prac_failed_feedback1_Stroop* updates
            
            # if prac_failed_feedback1_Stroop is starting this frame...
            if prac_failed_feedback1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_feedback1_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_feedback1_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_feedback1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_feedback1_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_feedback1_Stroop.status = STARTED
                prac_failed_feedback1_Stroop.setAutoDraw(True)
            
            # if prac_failed_feedback1_Stroop is active this frame...
            if prac_failed_feedback1_Stroop.status == STARTED:
                # update params
                pass
            
            # *prac_failed_feedback2_Stroop* updates
            
            # if prac_failed_feedback2_Stroop is starting this frame...
            if prac_failed_feedback2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_feedback2_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_feedback2_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_feedback2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_feedback2_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_feedback2_Stroop.status = STARTED
                prac_failed_feedback2_Stroop.setAutoDraw(True)
            
            # if prac_failed_feedback2_Stroop is active this frame...
            if prac_failed_feedback2_Stroop.status == STARTED:
                # update params
                pass
            
            # *prac_failed_key_Stroop* updates
            
            # if prac_failed_key_Stroop is starting this frame...
            if prac_failed_key_Stroop.status == NOT_STARTED and t >= 3-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_key_Stroop.frameNStart = frameN  # exact frame index
                prac_failed_key_Stroop.tStart = t  # local t and not account for scr refresh
                prac_failed_key_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_key_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_key_Stroop.status = STARTED
                # keyboard checking is just starting
                prac_failed_key_Stroop.clock.reset()  # now t=0
            if prac_failed_key_Stroop.status == STARTED:
                theseKeys = prac_failed_key_Stroop.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _prac_failed_key_Stroop_allKeys.extend(theseKeys)
                if len(_prac_failed_key_Stroop_allKeys):
                    prac_failed_key_Stroop.keys = _prac_failed_key_Stroop_allKeys[-1].name  # just the last key pressed
                    prac_failed_key_Stroop.rt = _prac_failed_key_Stroop_allKeys[-1].rt
                    prac_failed_key_Stroop.duration = _prac_failed_key_Stroop_allKeys[-1].duration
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
                    currentRoutine=prac_failed_Stroop,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                prac_failed_Stroop.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if prac_failed_Stroop.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in prac_failed_Stroop.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "prac_failed_Stroop" ---
        for thisComponent in prac_failed_Stroop.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for prac_failed_Stroop
        prac_failed_Stroop.tStop = globalClock.getTime(format='float')
        prac_failed_Stroop.tStopRefresh = tThisFlipGlobal
        # the Routine "prac_failed_Stroop" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisPrac_repeat_Stroop as finished
        if hasattr(thisPrac_repeat_Stroop, 'status'):
            thisPrac_repeat_Stroop.status = FINISHED
        # if awaiting a pause, pause now
        if prac_repeat_Stroop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            prac_repeat_Stroop.status = STARTED
        thisExp.nextEntry()
        
    # completed 999.0 repeats of 'prac_repeat_Stroop'
    prac_repeat_Stroop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "prac_passed_Stroop" ---
    # create an object to store info about Routine prac_passed_Stroop
    prac_passed_Stroop = data.Routine(
        name='prac_passed_Stroop',
        components=[crit_instructions1_Stroop, crit_instructions2_Stroop, crit_instructions3_Stroop, crit_instructions4_Stroop, crit_instructions5_Stroop, crit_instructions6_Stroop, crit_example_stim1_Stroop, crit_example_resp1_Stroop, crit_example_resp2_Stroop, crit_example_feedback1_Stroop, crit_example_feedback2_Stroop, begin_crit_Stroop],
    )
    prac_passed_Stroop.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from skipCode6_Stroop
    if skipStroop == True:
        continueRoutine = False
    # Run 'Begin Routine' code from reset_score_Stroop
    score = 0
    Trial = 0
    # create starting attributes for begin_crit_Stroop
    begin_crit_Stroop.keys = []
    begin_crit_Stroop.rt = []
    _begin_crit_Stroop_allKeys = []
    # store start times for prac_passed_Stroop
    prac_passed_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    prac_passed_Stroop.tStart = globalClock.getTime(format='float')
    prac_passed_Stroop.status = STARTED
    prac_passed_Stroop.maxDuration = None
    # keep track of which components have finished
    prac_passed_StroopComponents = prac_passed_Stroop.components
    for thisComponent in prac_passed_Stroop.components:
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
    
    # --- Run Routine "prac_passed_Stroop" ---
    thisExp.currentRoutine = prac_passed_Stroop
    prac_passed_Stroop.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *crit_instructions1_Stroop* updates
        
        # if crit_instructions1_Stroop is starting this frame...
        if crit_instructions1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions1_Stroop.frameNStart = frameN  # exact frame index
            crit_instructions1_Stroop.tStart = t  # local t and not account for scr refresh
            crit_instructions1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions1_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions1_Stroop.status = STARTED
            crit_instructions1_Stroop.setAutoDraw(True)
        
        # if crit_instructions1_Stroop is active this frame...
        if crit_instructions1_Stroop.status == STARTED:
            # update params
            pass
        
        # *crit_instructions2_Stroop* updates
        
        # if crit_instructions2_Stroop is starting this frame...
        if crit_instructions2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions2_Stroop.frameNStart = frameN  # exact frame index
            crit_instructions2_Stroop.tStart = t  # local t and not account for scr refresh
            crit_instructions2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions2_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions2_Stroop.status = STARTED
            crit_instructions2_Stroop.setAutoDraw(True)
        
        # if crit_instructions2_Stroop is active this frame...
        if crit_instructions2_Stroop.status == STARTED:
            # update params
            pass
        
        # *crit_instructions3_Stroop* updates
        
        # if crit_instructions3_Stroop is starting this frame...
        if crit_instructions3_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions3_Stroop.frameNStart = frameN  # exact frame index
            crit_instructions3_Stroop.tStart = t  # local t and not account for scr refresh
            crit_instructions3_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions3_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions3_Stroop.status = STARTED
            crit_instructions3_Stroop.setAutoDraw(True)
        
        # if crit_instructions3_Stroop is active this frame...
        if crit_instructions3_Stroop.status == STARTED:
            # update params
            pass
        
        # *crit_instructions4_Stroop* updates
        
        # if crit_instructions4_Stroop is starting this frame...
        if crit_instructions4_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions4_Stroop.frameNStart = frameN  # exact frame index
            crit_instructions4_Stroop.tStart = t  # local t and not account for scr refresh
            crit_instructions4_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions4_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions4_Stroop.status = STARTED
            crit_instructions4_Stroop.setAutoDraw(True)
        
        # if crit_instructions4_Stroop is active this frame...
        if crit_instructions4_Stroop.status == STARTED:
            # update params
            pass
        
        # *crit_instructions5_Stroop* updates
        
        # if crit_instructions5_Stroop is starting this frame...
        if crit_instructions5_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions5_Stroop.frameNStart = frameN  # exact frame index
            crit_instructions5_Stroop.tStart = t  # local t and not account for scr refresh
            crit_instructions5_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions5_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions5_Stroop.status = STARTED
            crit_instructions5_Stroop.setAutoDraw(True)
        
        # if crit_instructions5_Stroop is active this frame...
        if crit_instructions5_Stroop.status == STARTED:
            # update params
            pass
        
        # *crit_instructions6_Stroop* updates
        
        # if crit_instructions6_Stroop is starting this frame...
        if crit_instructions6_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions6_Stroop.frameNStart = frameN  # exact frame index
            crit_instructions6_Stroop.tStart = t  # local t and not account for scr refresh
            crit_instructions6_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions6_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions6_Stroop.status = STARTED
            crit_instructions6_Stroop.setAutoDraw(True)
        
        # if crit_instructions6_Stroop is active this frame...
        if crit_instructions6_Stroop.status == STARTED:
            # update params
            pass
        
        # *crit_example_stim1_Stroop* updates
        
        # if crit_example_stim1_Stroop is starting this frame...
        if crit_example_stim1_Stroop.status == NOT_STARTED and t >= 0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_stim1_Stroop.frameNStart = frameN  # exact frame index
            crit_example_stim1_Stroop.tStart = t  # local t and not account for scr refresh
            crit_example_stim1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_stim1_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_stim1_Stroop.status = STARTED
            crit_example_stim1_Stroop.setAutoDraw(True)
        
        # if crit_example_stim1_Stroop is active this frame...
        if crit_example_stim1_Stroop.status == STARTED:
            # update params
            pass
        
        # *crit_example_resp1_Stroop* updates
        
        # if crit_example_resp1_Stroop is starting this frame...
        if crit_example_resp1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_resp1_Stroop.frameNStart = frameN  # exact frame index
            crit_example_resp1_Stroop.tStart = t  # local t and not account for scr refresh
            crit_example_resp1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_resp1_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_resp1_Stroop.status = STARTED
            crit_example_resp1_Stroop.setAutoDraw(True)
        
        # if crit_example_resp1_Stroop is active this frame...
        if crit_example_resp1_Stroop.status == STARTED:
            # update params
            pass
        
        # *crit_example_resp2_Stroop* updates
        
        # if crit_example_resp2_Stroop is starting this frame...
        if crit_example_resp2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_resp2_Stroop.frameNStart = frameN  # exact frame index
            crit_example_resp2_Stroop.tStart = t  # local t and not account for scr refresh
            crit_example_resp2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_resp2_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_resp2_Stroop.status = STARTED
            crit_example_resp2_Stroop.setAutoDraw(True)
        
        # if crit_example_resp2_Stroop is active this frame...
        if crit_example_resp2_Stroop.status == STARTED:
            # update params
            pass
        
        # *crit_example_feedback1_Stroop* updates
        
        # if crit_example_feedback1_Stroop is starting this frame...
        if crit_example_feedback1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_feedback1_Stroop.frameNStart = frameN  # exact frame index
            crit_example_feedback1_Stroop.tStart = t  # local t and not account for scr refresh
            crit_example_feedback1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_feedback1_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_feedback1_Stroop.status = STARTED
            crit_example_feedback1_Stroop.setAutoDraw(True)
        
        # if crit_example_feedback1_Stroop is active this frame...
        if crit_example_feedback1_Stroop.status == STARTED:
            # update params
            pass
        
        # *crit_example_feedback2_Stroop* updates
        
        # if crit_example_feedback2_Stroop is starting this frame...
        if crit_example_feedback2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_feedback2_Stroop.frameNStart = frameN  # exact frame index
            crit_example_feedback2_Stroop.tStart = t  # local t and not account for scr refresh
            crit_example_feedback2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_feedback2_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_feedback2_Stroop.status = STARTED
            crit_example_feedback2_Stroop.setAutoDraw(True)
        
        # if crit_example_feedback2_Stroop is active this frame...
        if crit_example_feedback2_Stroop.status == STARTED:
            # update params
            pass
        
        # *begin_crit_Stroop* updates
        
        # if begin_crit_Stroop is starting this frame...
        if begin_crit_Stroop.status == NOT_STARTED and t >= 3-frameTolerance:
            # keep track of start time/frame for later
            begin_crit_Stroop.frameNStart = frameN  # exact frame index
            begin_crit_Stroop.tStart = t  # local t and not account for scr refresh
            begin_crit_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(begin_crit_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            begin_crit_Stroop.status = STARTED
            # keyboard checking is just starting
            begin_crit_Stroop.clock.reset()  # now t=0
        if begin_crit_Stroop.status == STARTED:
            theseKeys = begin_crit_Stroop.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _begin_crit_Stroop_allKeys.extend(theseKeys)
            if len(_begin_crit_Stroop_allKeys):
                begin_crit_Stroop.keys = _begin_crit_Stroop_allKeys[-1].name  # just the last key pressed
                begin_crit_Stroop.rt = _begin_crit_Stroop_allKeys[-1].rt
                begin_crit_Stroop.duration = _begin_crit_Stroop_allKeys[-1].duration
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
                currentRoutine=prac_passed_Stroop,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            prac_passed_Stroop.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if prac_passed_Stroop.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in prac_passed_Stroop.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "prac_passed_Stroop" ---
    for thisComponent in prac_passed_Stroop.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for prac_passed_Stroop
    prac_passed_Stroop.tStop = globalClock.getTime(format='float')
    prac_passed_Stroop.tStopRefresh = tThisFlipGlobal
    thisExp.nextEntry()
    # the Routine "prac_passed_Stroop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "crit_countdown_Stroop" ---
    # create an object to store info about Routine crit_countdown_Stroop
    crit_countdown_Stroop = data.Routine(
        name='crit_countdown_Stroop',
        components=[critCount3_Stroop, critCount2_Stroop, critCount1_Stroop, critCount_heading_Stroop],
    )
    crit_countdown_Stroop.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from skipCode7_Stroop
    if skipStroop == True:
        continueRoutine = False
    # store start times for crit_countdown_Stroop
    crit_countdown_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    crit_countdown_Stroop.tStart = globalClock.getTime(format='float')
    crit_countdown_Stroop.status = STARTED
    crit_countdown_Stroop.maxDuration = None
    # keep track of which components have finished
    crit_countdown_StroopComponents = crit_countdown_Stroop.components
    for thisComponent in crit_countdown_Stroop.components:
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
    
    # --- Run Routine "crit_countdown_Stroop" ---
    thisExp.currentRoutine = crit_countdown_Stroop
    crit_countdown_Stroop.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 3.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *critCount3_Stroop* updates
        
        # if critCount3_Stroop is starting this frame...
        if critCount3_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            critCount3_Stroop.frameNStart = frameN  # exact frame index
            critCount3_Stroop.tStart = t  # local t and not account for scr refresh
            critCount3_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount3_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount3_Stroop.status = STARTED
            critCount3_Stroop.setAutoDraw(True)
        
        # if critCount3_Stroop is active this frame...
        if critCount3_Stroop.status == STARTED:
            # update params
            pass
        
        # if critCount3_Stroop is stopping this frame...
        if critCount3_Stroop.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount3_Stroop.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                critCount3_Stroop.tStop = t  # not accounting for scr refresh
                critCount3_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                critCount3_Stroop.frameNStop = frameN  # exact frame index
                # update status
                critCount3_Stroop.status = FINISHED
                critCount3_Stroop.setAutoDraw(False)
        
        # *critCount2_Stroop* updates
        
        # if critCount2_Stroop is starting this frame...
        if critCount2_Stroop.status == NOT_STARTED and t >= 1.0-frameTolerance:
            # keep track of start time/frame for later
            critCount2_Stroop.frameNStart = frameN  # exact frame index
            critCount2_Stroop.tStart = t  # local t and not account for scr refresh
            critCount2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount2_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount2_Stroop.status = STARTED
            critCount2_Stroop.setAutoDraw(True)
        
        # if critCount2_Stroop is active this frame...
        if critCount2_Stroop.status == STARTED:
            # update params
            pass
        
        # if critCount2_Stroop is stopping this frame...
        if critCount2_Stroop.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount2_Stroop.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                critCount2_Stroop.tStop = t  # not accounting for scr refresh
                critCount2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                critCount2_Stroop.frameNStop = frameN  # exact frame index
                # update status
                critCount2_Stroop.status = FINISHED
                critCount2_Stroop.setAutoDraw(False)
        
        # *critCount1_Stroop* updates
        
        # if critCount1_Stroop is starting this frame...
        if critCount1_Stroop.status == NOT_STARTED and t >= 2-frameTolerance:
            # keep track of start time/frame for later
            critCount1_Stroop.frameNStart = frameN  # exact frame index
            critCount1_Stroop.tStart = t  # local t and not account for scr refresh
            critCount1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount1_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount1_Stroop.status = STARTED
            critCount1_Stroop.setAutoDraw(True)
        
        # if critCount1_Stroop is active this frame...
        if critCount1_Stroop.status == STARTED:
            # update params
            pass
        
        # if critCount1_Stroop is stopping this frame...
        if critCount1_Stroop.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount1_Stroop.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                critCount1_Stroop.tStop = t  # not accounting for scr refresh
                critCount1_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                critCount1_Stroop.frameNStop = frameN  # exact frame index
                # update status
                critCount1_Stroop.status = FINISHED
                critCount1_Stroop.setAutoDraw(False)
        
        # *critCount_heading_Stroop* updates
        
        # if critCount_heading_Stroop is starting this frame...
        if critCount_heading_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            critCount_heading_Stroop.frameNStart = frameN  # exact frame index
            critCount_heading_Stroop.tStart = t  # local t and not account for scr refresh
            critCount_heading_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount_heading_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount_heading_Stroop.status = STARTED
            critCount_heading_Stroop.setAutoDraw(True)
        
        # if critCount_heading_Stroop is active this frame...
        if critCount_heading_Stroop.status == STARTED:
            # update params
            pass
        
        # if critCount_heading_Stroop is stopping this frame...
        if critCount_heading_Stroop.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount_heading_Stroop.tStartRefresh + 3-frameTolerance:
                # keep track of stop time/frame for later
                critCount_heading_Stroop.tStop = t  # not accounting for scr refresh
                critCount_heading_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                critCount_heading_Stroop.frameNStop = frameN  # exact frame index
                # update status
                critCount_heading_Stroop.status = FINISHED
                critCount_heading_Stroop.setAutoDraw(False)
        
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
                currentRoutine=crit_countdown_Stroop,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            crit_countdown_Stroop.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if crit_countdown_Stroop.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in crit_countdown_Stroop.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "crit_countdown_Stroop" ---
    for thisComponent in crit_countdown_Stroop.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for crit_countdown_Stroop
    crit_countdown_Stroop.tStop = globalClock.getTime(format='float')
    crit_countdown_Stroop.tStopRefresh = tThisFlipGlobal
    # Run 'End Routine' code from trialClock2_Stroop
    trialClock.reset()
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if crit_countdown_Stroop.maxDurationReached:
        routineTimer.addTime(-crit_countdown_Stroop.maxDuration)
    elif crit_countdown_Stroop.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-3.000000)
    thisExp.nextEntry()
    
    # set up handler to look after randomisation of conditions etc
    critical_loop_Stroop = data.TrialHandler2(
        name='critical_loop_Stroop',
        nReps=999.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('stim/stim_sheet_Stroop.xlsx'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(critical_loop_Stroop)  # add the loop to the experiment
    thisCritical_loop_Stroop = critical_loop_Stroop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisCritical_loop_Stroop.rgb)
    if thisCritical_loop_Stroop != None:
        for paramName in thisCritical_loop_Stroop:
            globals()[paramName] = thisCritical_loop_Stroop[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisCritical_loop_Stroop in critical_loop_Stroop:
        critical_loop_Stroop.status = STARTED
        if hasattr(thisCritical_loop_Stroop, 'status'):
            thisCritical_loop_Stroop.status = STARTED
        currentLoop = critical_loop_Stroop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisCritical_loop_Stroop.rgb)
        if thisCritical_loop_Stroop != None:
            for paramName in thisCritical_loop_Stroop:
                globals()[paramName] = thisCritical_loop_Stroop[paramName]
        
        # --- Prepare to start Routine "crit_trials_Stroop" ---
        # create an object to store info about Routine crit_trials_Stroop
        crit_trials_Stroop = data.Routine(
            name='crit_trials_Stroop',
            components=[crit_stim_image_Stroop, crit_resp1_image_Stroop, crit_resp2_image_Stroop, crit_resp_Stroop, crit_score_heading_Stroop, crit_score_value_Stroop, crit_time_remaining1_Stroop],
        )
        crit_trials_Stroop.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from skipCode8_Stroop
        if skipStroop == True:
            critical_loop_Stroop.finished = True
            continueRoutine = False
        crit_stim_image_Stroop.setImage(stim)
        crit_resp1_image_Stroop.setImage(resp1)
        crit_resp2_image_Stroop.setImage(resp2)
        # create starting attributes for crit_resp_Stroop
        crit_resp_Stroop.keys = []
        crit_resp_Stroop.rt = []
        _crit_resp_Stroop_allKeys = []
        crit_score_value_Stroop.setText(score)
        # store start times for crit_trials_Stroop
        crit_trials_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        crit_trials_Stroop.tStart = globalClock.getTime(format='float')
        crit_trials_Stroop.status = STARTED
        crit_trials_Stroop.maxDuration = None
        # keep track of which components have finished
        crit_trials_StroopComponents = crit_trials_Stroop.components
        for thisComponent in crit_trials_Stroop.components:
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
        
        # --- Run Routine "crit_trials_Stroop" ---
        thisExp.currentRoutine = crit_trials_Stroop
        crit_trials_Stroop.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisCritical_loop_Stroop, 'status') and thisCritical_loop_Stroop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from crit_timer_Stroop
            if trialClock.getTime() > crit_time:
                continueRoutine = False  # stops current routine
                critical_loop_Stroop.finished = True   # ends the loop
            
            # Time progress bar
            timeRemaining = 1 - (trialClock.getTime() / crit_time)
            if timeRemaining < 0:
                timeRemaining = 0
            
            # *crit_stim_image_Stroop* updates
            
            # if crit_stim_image_Stroop is starting this frame...
            if crit_stim_image_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_stim_image_Stroop.frameNStart = frameN  # exact frame index
                crit_stim_image_Stroop.tStart = t  # local t and not account for scr refresh
                crit_stim_image_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_stim_image_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_stim_image_Stroop.status = STARTED
                crit_stim_image_Stroop.setAutoDraw(True)
            
            # if crit_stim_image_Stroop is active this frame...
            if crit_stim_image_Stroop.status == STARTED:
                # update params
                pass
            
            # *crit_resp1_image_Stroop* updates
            
            # if crit_resp1_image_Stroop is starting this frame...
            if crit_resp1_image_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp1_image_Stroop.frameNStart = frameN  # exact frame index
                crit_resp1_image_Stroop.tStart = t  # local t and not account for scr refresh
                crit_resp1_image_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp1_image_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp1_image_Stroop.status = STARTED
                crit_resp1_image_Stroop.setAutoDraw(True)
            
            # if crit_resp1_image_Stroop is active this frame...
            if crit_resp1_image_Stroop.status == STARTED:
                # update params
                pass
            
            # *crit_resp2_image_Stroop* updates
            
            # if crit_resp2_image_Stroop is starting this frame...
            if crit_resp2_image_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp2_image_Stroop.frameNStart = frameN  # exact frame index
                crit_resp2_image_Stroop.tStart = t  # local t and not account for scr refresh
                crit_resp2_image_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp2_image_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp2_image_Stroop.status = STARTED
                crit_resp2_image_Stroop.setAutoDraw(True)
            
            # if crit_resp2_image_Stroop is active this frame...
            if crit_resp2_image_Stroop.status == STARTED:
                # update params
                pass
            
            # *crit_resp_Stroop* updates
            
            # if crit_resp_Stroop is starting this frame...
            if crit_resp_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp_Stroop.frameNStart = frameN  # exact frame index
                crit_resp_Stroop.tStart = t  # local t and not account for scr refresh
                crit_resp_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp_Stroop.status = STARTED
                # keyboard checking is just starting
                crit_resp_Stroop.clock.reset()  # now t=0
            if crit_resp_Stroop.status == STARTED:
                theseKeys = crit_resp_Stroop.getKeys(keyList=['q','p'], ignoreKeys=["escape"], waitRelease=False)
                _crit_resp_Stroop_allKeys.extend(theseKeys)
                if len(_crit_resp_Stroop_allKeys):
                    crit_resp_Stroop.keys = _crit_resp_Stroop_allKeys[-1].name  # just the last key pressed
                    crit_resp_Stroop.rt = _crit_resp_Stroop_allKeys[-1].rt
                    crit_resp_Stroop.duration = _crit_resp_Stroop_allKeys[-1].duration
                    # a response ends the routine
                    continueRoutine = False
            
            # *crit_score_heading_Stroop* updates
            
            # if crit_score_heading_Stroop is starting this frame...
            if crit_score_heading_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_heading_Stroop.frameNStart = frameN  # exact frame index
                crit_score_heading_Stroop.tStart = t  # local t and not account for scr refresh
                crit_score_heading_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_heading_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_heading_Stroop.status = STARTED
                crit_score_heading_Stroop.setAutoDraw(True)
            
            # if crit_score_heading_Stroop is active this frame...
            if crit_score_heading_Stroop.status == STARTED:
                # update params
                pass
            
            # *crit_score_value_Stroop* updates
            
            # if crit_score_value_Stroop is starting this frame...
            if crit_score_value_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_value_Stroop.frameNStart = frameN  # exact frame index
                crit_score_value_Stroop.tStart = t  # local t and not account for scr refresh
                crit_score_value_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_value_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_value_Stroop.status = STARTED
                crit_score_value_Stroop.setAutoDraw(True)
            
            # if crit_score_value_Stroop is active this frame...
            if crit_score_value_Stroop.status == STARTED:
                # update params
                pass
            
            # *crit_time_remaining1_Stroop* updates
            
            # if crit_time_remaining1_Stroop is starting this frame...
            if crit_time_remaining1_Stroop.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                crit_time_remaining1_Stroop.frameNStart = frameN  # exact frame index
                crit_time_remaining1_Stroop.tStart = t  # local t and not account for scr refresh
                crit_time_remaining1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_time_remaining1_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_time_remaining1_Stroop.status = STARTED
                crit_time_remaining1_Stroop.setAutoDraw(True)
            
            # if crit_time_remaining1_Stroop is active this frame...
            if crit_time_remaining1_Stroop.status == STARTED:
                # update params
                crit_time_remaining1_Stroop.setProgress(timeRemaining, log=False)
            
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
                    currentRoutine=crit_trials_Stroop,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                crit_trials_Stroop.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if crit_trials_Stroop.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in crit_trials_Stroop.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "crit_trials_Stroop" ---
        for thisComponent in crit_trials_Stroop.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for crit_trials_Stroop
        crit_trials_Stroop.tStop = globalClock.getTime(format='float')
        crit_trials_Stroop.tStopRefresh = tThisFlipGlobal
        # the Routine "crit_trials_Stroop" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "crit_feedback_Stroop" ---
        # create an object to store info about Routine crit_feedback_Stroop
        crit_feedback_Stroop = data.Routine(
            name='crit_feedback_Stroop',
            components=[crit_stim_feedback_Stroop, crit_resp1_feedback_Stroop, crit_resp2_feedback_Stroop, crit_feedback_text1_Stroop, crit_feedback_text2_Stroop, crit_feedback1_Stroop, crit_feedback2_Stroop, crit_score_heading2_Stroop, crit_score_value2_Stroop, crit_time_remaining2_Stroop],
        )
        crit_feedback_Stroop.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        crit_stim_feedback_Stroop.setImage(stim)
        crit_resp1_feedback_Stroop.setImage(resp1)
        crit_resp2_feedback_Stroop.setImage(resp2)
        # Run 'Begin Routine' code from crit_feedback_data_Stroop
        # Determine feedback
        RESP = crit_resp_Stroop.keys
        RT = crit_resp_Stroop.rt
        Trial += 1
        
        if trialClock.getTime() <= crit_time:
            if RESP == CRESP: # Set correct values
                ACC = 1
                feedback_txt = "Correct!"
                score += 1
                score_feedback = "Score +1"
                correct_sound.setVolume(1)
                correct_sound.play()
            else: # Set incorrect values
                ACC = 0
                feedback_txt = "Incorrect!"
                score -= 1
                score_feedback = "Score -1"
                incorrect_sound.setVolume(1)
                incorrect_sound.play()
        
        # Save data
        if trialClock.getTime() <= crit_time:
            thisExp.addData("Trial",Trial)
            thisExp.addData("RESP",RESP)
            thisExp.addData("RT",RT)
            thisExp.addData("Score",score)
            thisExp.addData("ACC",ACC)
            thisExp.addData("PRACRIT","Crit")
            thisExp.addData("Task","Stroop")
        crit_feedback_text1_Stroop.setText(feedback_txt)
        crit_feedback_text2_Stroop.setText(score_feedback)
        crit_feedback1_Stroop.setImage(feedback1)
        crit_feedback2_Stroop.setImage(feedback2)
        crit_score_value2_Stroop.setText(score)
        # store start times for crit_feedback_Stroop
        crit_feedback_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        crit_feedback_Stroop.tStart = globalClock.getTime(format='float')
        crit_feedback_Stroop.status = STARTED
        crit_feedback_Stroop.maxDuration = None
        # keep track of which components have finished
        crit_feedback_StroopComponents = crit_feedback_Stroop.components
        for thisComponent in crit_feedback_Stroop.components:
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
        
        # --- Run Routine "crit_feedback_Stroop" ---
        thisExp.currentRoutine = crit_feedback_Stroop
        crit_feedback_Stroop.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisCritical_loop_Stroop, 'status') and thisCritical_loop_Stroop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from crit_timer2_Stroop
            if trialClock.getTime() > crit_time:
                continueRoutine = False  # stops current routine
                critical_loop_Stroop.finished = True   # ends the loop
            
            # Time progress bar
            timeRemaining = 1 - (trialClock.getTime() / crit_time)
            if timeRemaining < 0:
                timeRemaining = 0
            
            # *crit_stim_feedback_Stroop* updates
            
            # if crit_stim_feedback_Stroop is starting this frame...
            if crit_stim_feedback_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_stim_feedback_Stroop.frameNStart = frameN  # exact frame index
                crit_stim_feedback_Stroop.tStart = t  # local t and not account for scr refresh
                crit_stim_feedback_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_stim_feedback_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_stim_feedback_Stroop.status = STARTED
                crit_stim_feedback_Stroop.setAutoDraw(True)
            
            # if crit_stim_feedback_Stroop is active this frame...
            if crit_stim_feedback_Stroop.status == STARTED:
                # update params
                pass
            
            # if crit_stim_feedback_Stroop is stopping this frame...
            if crit_stim_feedback_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_stim_feedback_Stroop.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_stim_feedback_Stroop.tStop = t  # not accounting for scr refresh
                    crit_stim_feedback_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_stim_feedback_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    crit_stim_feedback_Stroop.status = FINISHED
                    crit_stim_feedback_Stroop.setAutoDraw(False)
            
            # *crit_resp1_feedback_Stroop* updates
            
            # if crit_resp1_feedback_Stroop is starting this frame...
            if crit_resp1_feedback_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp1_feedback_Stroop.frameNStart = frameN  # exact frame index
                crit_resp1_feedback_Stroop.tStart = t  # local t and not account for scr refresh
                crit_resp1_feedback_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp1_feedback_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp1_feedback_Stroop.status = STARTED
                crit_resp1_feedback_Stroop.setAutoDraw(True)
            
            # if crit_resp1_feedback_Stroop is active this frame...
            if crit_resp1_feedback_Stroop.status == STARTED:
                # update params
                pass
            
            # if crit_resp1_feedback_Stroop is stopping this frame...
            if crit_resp1_feedback_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_resp1_feedback_Stroop.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_resp1_feedback_Stroop.tStop = t  # not accounting for scr refresh
                    crit_resp1_feedback_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_resp1_feedback_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    crit_resp1_feedback_Stroop.status = FINISHED
                    crit_resp1_feedback_Stroop.setAutoDraw(False)
            
            # *crit_resp2_feedback_Stroop* updates
            
            # if crit_resp2_feedback_Stroop is starting this frame...
            if crit_resp2_feedback_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp2_feedback_Stroop.frameNStart = frameN  # exact frame index
                crit_resp2_feedback_Stroop.tStart = t  # local t and not account for scr refresh
                crit_resp2_feedback_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp2_feedback_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp2_feedback_Stroop.status = STARTED
                crit_resp2_feedback_Stroop.setAutoDraw(True)
            
            # if crit_resp2_feedback_Stroop is active this frame...
            if crit_resp2_feedback_Stroop.status == STARTED:
                # update params
                pass
            
            # if crit_resp2_feedback_Stroop is stopping this frame...
            if crit_resp2_feedback_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_resp2_feedback_Stroop.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_resp2_feedback_Stroop.tStop = t  # not accounting for scr refresh
                    crit_resp2_feedback_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_resp2_feedback_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    crit_resp2_feedback_Stroop.status = FINISHED
                    crit_resp2_feedback_Stroop.setAutoDraw(False)
            
            # *crit_feedback_text1_Stroop* updates
            
            # if crit_feedback_text1_Stroop is starting this frame...
            if crit_feedback_text1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback_text1_Stroop.frameNStart = frameN  # exact frame index
                crit_feedback_text1_Stroop.tStart = t  # local t and not account for scr refresh
                crit_feedback_text1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback_text1_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback_text1_Stroop.status = STARTED
                crit_feedback_text1_Stroop.setAutoDraw(True)
            
            # if crit_feedback_text1_Stroop is active this frame...
            if crit_feedback_text1_Stroop.status == STARTED:
                # update params
                pass
            
            # if crit_feedback_text1_Stroop is stopping this frame...
            if crit_feedback_text1_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback_text1_Stroop.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback_text1_Stroop.tStop = t  # not accounting for scr refresh
                    crit_feedback_text1_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback_text1_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback_text1_Stroop.status = FINISHED
                    crit_feedback_text1_Stroop.setAutoDraw(False)
            
            # *crit_feedback_text2_Stroop* updates
            
            # if crit_feedback_text2_Stroop is starting this frame...
            if crit_feedback_text2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback_text2_Stroop.frameNStart = frameN  # exact frame index
                crit_feedback_text2_Stroop.tStart = t  # local t and not account for scr refresh
                crit_feedback_text2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback_text2_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback_text2_Stroop.status = STARTED
                crit_feedback_text2_Stroop.setAutoDraw(True)
            
            # if crit_feedback_text2_Stroop is active this frame...
            if crit_feedback_text2_Stroop.status == STARTED:
                # update params
                pass
            
            # if crit_feedback_text2_Stroop is stopping this frame...
            if crit_feedback_text2_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback_text2_Stroop.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback_text2_Stroop.tStop = t  # not accounting for scr refresh
                    crit_feedback_text2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback_text2_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback_text2_Stroop.status = FINISHED
                    crit_feedback_text2_Stroop.setAutoDraw(False)
            
            # *crit_feedback1_Stroop* updates
            
            # if crit_feedback1_Stroop is starting this frame...
            if crit_feedback1_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback1_Stroop.frameNStart = frameN  # exact frame index
                crit_feedback1_Stroop.tStart = t  # local t and not account for scr refresh
                crit_feedback1_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback1_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback1_Stroop.status = STARTED
                crit_feedback1_Stroop.setAutoDraw(True)
            
            # if crit_feedback1_Stroop is active this frame...
            if crit_feedback1_Stroop.status == STARTED:
                # update params
                pass
            
            # if crit_feedback1_Stroop is stopping this frame...
            if crit_feedback1_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback1_Stroop.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback1_Stroop.tStop = t  # not accounting for scr refresh
                    crit_feedback1_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback1_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback1_Stroop.status = FINISHED
                    crit_feedback1_Stroop.setAutoDraw(False)
            
            # *crit_feedback2_Stroop* updates
            
            # if crit_feedback2_Stroop is starting this frame...
            if crit_feedback2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback2_Stroop.frameNStart = frameN  # exact frame index
                crit_feedback2_Stroop.tStart = t  # local t and not account for scr refresh
                crit_feedback2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback2_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback2_Stroop.status = STARTED
                crit_feedback2_Stroop.setAutoDraw(True)
            
            # if crit_feedback2_Stroop is active this frame...
            if crit_feedback2_Stroop.status == STARTED:
                # update params
                pass
            
            # if crit_feedback2_Stroop is stopping this frame...
            if crit_feedback2_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback2_Stroop.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback2_Stroop.tStop = t  # not accounting for scr refresh
                    crit_feedback2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback2_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback2_Stroop.status = FINISHED
                    crit_feedback2_Stroop.setAutoDraw(False)
            
            # *crit_score_heading2_Stroop* updates
            
            # if crit_score_heading2_Stroop is starting this frame...
            if crit_score_heading2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_heading2_Stroop.frameNStart = frameN  # exact frame index
                crit_score_heading2_Stroop.tStart = t  # local t and not account for scr refresh
                crit_score_heading2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_heading2_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_heading2_Stroop.status = STARTED
                crit_score_heading2_Stroop.setAutoDraw(True)
            
            # if crit_score_heading2_Stroop is active this frame...
            if crit_score_heading2_Stroop.status == STARTED:
                # update params
                pass
            
            # if crit_score_heading2_Stroop is stopping this frame...
            if crit_score_heading2_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_score_heading2_Stroop.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_score_heading2_Stroop.tStop = t  # not accounting for scr refresh
                    crit_score_heading2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_score_heading2_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    crit_score_heading2_Stroop.status = FINISHED
                    crit_score_heading2_Stroop.setAutoDraw(False)
            
            # *crit_score_value2_Stroop* updates
            
            # if crit_score_value2_Stroop is starting this frame...
            if crit_score_value2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_value2_Stroop.frameNStart = frameN  # exact frame index
                crit_score_value2_Stroop.tStart = t  # local t and not account for scr refresh
                crit_score_value2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_value2_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_value2_Stroop.status = STARTED
                crit_score_value2_Stroop.setAutoDraw(True)
            
            # if crit_score_value2_Stroop is active this frame...
            if crit_score_value2_Stroop.status == STARTED:
                # update params
                pass
            
            # if crit_score_value2_Stroop is stopping this frame...
            if crit_score_value2_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_score_value2_Stroop.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_score_value2_Stroop.tStop = t  # not accounting for scr refresh
                    crit_score_value2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_score_value2_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    crit_score_value2_Stroop.status = FINISHED
                    crit_score_value2_Stroop.setAutoDraw(False)
            
            # *crit_time_remaining2_Stroop* updates
            
            # if crit_time_remaining2_Stroop is starting this frame...
            if crit_time_remaining2_Stroop.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                crit_time_remaining2_Stroop.frameNStart = frameN  # exact frame index
                crit_time_remaining2_Stroop.tStart = t  # local t and not account for scr refresh
                crit_time_remaining2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_time_remaining2_Stroop, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_time_remaining2_Stroop.status = STARTED
                crit_time_remaining2_Stroop.setAutoDraw(True)
            
            # if crit_time_remaining2_Stroop is active this frame...
            if crit_time_remaining2_Stroop.status == STARTED:
                # update params
                crit_time_remaining2_Stroop.setProgress(timeRemaining, log=False)
            
            # if crit_time_remaining2_Stroop is stopping this frame...
            if crit_time_remaining2_Stroop.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_time_remaining2_Stroop.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_time_remaining2_Stroop.tStop = t  # not accounting for scr refresh
                    crit_time_remaining2_Stroop.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_time_remaining2_Stroop.frameNStop = frameN  # exact frame index
                    # update status
                    crit_time_remaining2_Stroop.status = FINISHED
                    crit_time_remaining2_Stroop.setAutoDraw(False)
            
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
                    currentRoutine=crit_feedback_Stroop,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                crit_feedback_Stroop.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if crit_feedback_Stroop.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in crit_feedback_Stroop.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "crit_feedback_Stroop" ---
        for thisComponent in crit_feedback_Stroop.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for crit_feedback_Stroop
        crit_feedback_Stroop.tStop = globalClock.getTime(format='float')
        crit_feedback_Stroop.tStopRefresh = tThisFlipGlobal
        # Run 'End Routine' code from crit_feedback_data_Stroop
        # Store trial type data
        if trialClock.getTime() <= crit_time:
            if ACC:
                if trial_type == "Fully_Congruent":
                    Fully_Congruent_Correct += 1
                if trial_type == "Fully_Incongruent":
                    Fully_Incongruent_Correct += 1
                if trial_type == "StimCongruent_RespIncongruent":
                    StimCongruent_RespIncongruent_Correct += 1
                if trial_type == "StimIncongruent_RespCongruent":
                    StimIncongruent_RespCongruent_Correct += 1
            elif not ACC:
                if trial_type == "Fully_Congruent":
                    Fully_Congruent_Incorrect += 1
                if trial_type == "Fully_Incongruent":
                    Fully_Incongruent_Incorrect += 1
                if trial_type == "StimCongruent_RespIncongruent":
                    StimCongruent_RespIncongruent_Incorrect += 1
                if trial_type == "StimIncongruent_RespCongruent":
                    StimIncongruent_RespCongruent_Incorrect += 1
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if crit_feedback_Stroop.maxDurationReached:
            routineTimer.addTime(-crit_feedback_Stroop.maxDuration)
        elif crit_feedback_Stroop.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        # mark thisCritical_loop_Stroop as finished
        if hasattr(thisCritical_loop_Stroop, 'status'):
            thisCritical_loop_Stroop.status = FINISHED
        # if awaiting a pause, pause now
        if critical_loop_Stroop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            critical_loop_Stroop.status = STARTED
        thisExp.nextEntry()
        
    # completed 999.0 repeats of 'critical_loop_Stroop'
    critical_loop_Stroop.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "finished_Stroop" ---
    # create an object to store info about Routine finished_Stroop
    finished_Stroop = data.Routine(
        name='finished_Stroop',
        components=[finished_text_Stroop, finished_text2_Stroop, final_score_Stroop, final_score_vlaue_Stroop, begin_Flanker],
    )
    finished_Stroop.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from skipCode9_Stroop
    if skipStroop == True:
        continueRoutine = False
    final_score_vlaue_Stroop.setText(score)
    # Run 'Begin Routine' code from save_final_data_Stroop
    #Save final scores
    thisExp.addData("Fully Congruent Correct",Fully_Congruent_Correct)
    thisExp.addData("Fully Congruent Incorrect",Fully_Congruent_Incorrect)
    
    thisExp.addData("Fully Incongruent Correct",Fully_Incongruent_Correct)
    thisExp.addData("Fully Incongruent Incorrect",Fully_Incongruent_Incorrect)
    
    thisExp.addData("StimCongruent RespIncongruent Correct",StimCongruent_RespIncongruent_Correct)
    thisExp.addData("StimCongruent RespIncongruent Incorrect",StimCongruent_RespIncongruent_Incorrect)
    
    thisExp.addData("StimIncongruent RespCongruent Correct",StimIncongruent_RespCongruent_Correct)
    thisExp.addData("StimIncongruent RespCongruent Incorrect",StimIncongruent_RespCongruent_Incorrect)
    
    total_correct = Fully_Congruent_Correct + Fully_Incongruent_Correct + StimCongruent_RespIncongruent_Correct + StimIncongruent_RespCongruent_Correct
    total_incorrect = Fully_Congruent_Incorrect + Fully_Incongruent_Incorrect + StimCongruent_RespIncongruent_Incorrect + StimIncongruent_RespCongruent_Incorrect
    
    thisExp.addData("Total Correct",total_correct)
    thisExp.addData("Total Incorrect",total_incorrect)
    
    thisExp.addData("Final Score",score)
    thisExp.addData("PracRepeats",PracRepeats)
    
    # Save completion time
    CompletionTime = runningClock.getTime() / 60
    thisExp.addData("Completion Time",CompletionTime)
    thisExp.addData("Task","Stroop")
    
    # create starting attributes for begin_Flanker
    begin_Flanker.keys = []
    begin_Flanker.rt = []
    _begin_Flanker_allKeys = []
    # store start times for finished_Stroop
    finished_Stroop.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    finished_Stroop.tStart = globalClock.getTime(format='float')
    finished_Stroop.status = STARTED
    finished_Stroop.maxDuration = None
    # keep track of which components have finished
    finished_StroopComponents = finished_Stroop.components
    for thisComponent in finished_Stroop.components:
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
    
    # --- Run Routine "finished_Stroop" ---
    thisExp.currentRoutine = finished_Stroop
    finished_Stroop.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *finished_text_Stroop* updates
        
        # if finished_text_Stroop is starting this frame...
        if finished_text_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            finished_text_Stroop.frameNStart = frameN  # exact frame index
            finished_text_Stroop.tStart = t  # local t and not account for scr refresh
            finished_text_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(finished_text_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            finished_text_Stroop.status = STARTED
            finished_text_Stroop.setAutoDraw(True)
        
        # if finished_text_Stroop is active this frame...
        if finished_text_Stroop.status == STARTED:
            # update params
            pass
        
        # *finished_text2_Stroop* updates
        
        # if finished_text2_Stroop is starting this frame...
        if finished_text2_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            finished_text2_Stroop.frameNStart = frameN  # exact frame index
            finished_text2_Stroop.tStart = t  # local t and not account for scr refresh
            finished_text2_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(finished_text2_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            finished_text2_Stroop.status = STARTED
            finished_text2_Stroop.setAutoDraw(True)
        
        # if finished_text2_Stroop is active this frame...
        if finished_text2_Stroop.status == STARTED:
            # update params
            pass
        
        # *final_score_Stroop* updates
        
        # if final_score_Stroop is starting this frame...
        if final_score_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            final_score_Stroop.frameNStart = frameN  # exact frame index
            final_score_Stroop.tStart = t  # local t and not account for scr refresh
            final_score_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(final_score_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            final_score_Stroop.status = STARTED
            final_score_Stroop.setAutoDraw(True)
        
        # if final_score_Stroop is active this frame...
        if final_score_Stroop.status == STARTED:
            # update params
            pass
        
        # *final_score_vlaue_Stroop* updates
        
        # if final_score_vlaue_Stroop is starting this frame...
        if final_score_vlaue_Stroop.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            final_score_vlaue_Stroop.frameNStart = frameN  # exact frame index
            final_score_vlaue_Stroop.tStart = t  # local t and not account for scr refresh
            final_score_vlaue_Stroop.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(final_score_vlaue_Stroop, 'tStartRefresh')  # time at next scr refresh
            # update status
            final_score_vlaue_Stroop.status = STARTED
            final_score_vlaue_Stroop.setAutoDraw(True)
        
        # if final_score_vlaue_Stroop is active this frame...
        if final_score_vlaue_Stroop.status == STARTED:
            # update params
            pass
        
        # *begin_Flanker* updates
        
        # if begin_Flanker is starting this frame...
        if begin_Flanker.status == NOT_STARTED and t >= 0.5-frameTolerance:
            # keep track of start time/frame for later
            begin_Flanker.frameNStart = frameN  # exact frame index
            begin_Flanker.tStart = t  # local t and not account for scr refresh
            begin_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(begin_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            begin_Flanker.status = STARTED
            # keyboard checking is just starting
            begin_Flanker.clock.reset()  # now t=0
        if begin_Flanker.status == STARTED:
            theseKeys = begin_Flanker.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _begin_Flanker_allKeys.extend(theseKeys)
            if len(_begin_Flanker_allKeys):
                begin_Flanker.keys = _begin_Flanker_allKeys[-1].name  # just the last key pressed
                begin_Flanker.rt = _begin_Flanker_allKeys[-1].rt
                begin_Flanker.duration = _begin_Flanker_allKeys[-1].duration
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
                currentRoutine=finished_Stroop,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            finished_Stroop.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if finished_Stroop.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in finished_Stroop.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "finished_Stroop" ---
    for thisComponent in finished_Stroop.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for finished_Stroop
    finished_Stroop.tStop = globalClock.getTime(format='float')
    finished_Stroop.tStopRefresh = tThisFlipGlobal
    # Run 'End Routine' code from save_final_data_Stroop
    # Reset variables
    Trial = 0
    ACC = 0
    score = 0
    pass_prac = 0
    time_out = 0
    
    Fully_Congruent_Correct = 0
    Fully_Incongruent_Correct = 0
    StimCongruent_RespIncongruent_Correct = 0
    StimIncongruent_RespCongruent_Correct = 0
    
    Fully_Congruent_Incorrect = 0
    Fully_Incongruent_Incorrect = 0
    StimCongruent_RespIncongruent_Incorrect = 0
    StimIncongruent_RespCongruent_Incorrect = 0
    
    PracRepeats = 0
    thisExp.nextEntry()
    # the Routine "finished_Stroop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "prac_instructions_Flanker" ---
    # create an object to store info about Routine prac_instructions_Flanker
    prac_instructions_Flanker = data.Routine(
        name='prac_instructions_Flanker',
        components=[prac_instructions1_Flanker, prac_instructions2_Flanker, prac_instructions3_Flanker, prac_instructions4_Flanker, prac_instructions5_Flanker, prac_instructions6_Flanker, prac_example_stim1_Flanker, prac_example_resp1_Flanker, prac_example_resp2_Flanker, prac_example_feedback1_Flanker, prac_example_feedback2_Flanker, begin_prac_Flanker],
    )
    prac_instructions_Flanker.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from skipCode1_Flanker
    if skipFlanker == True:
        continueRoutine = False
    # create starting attributes for begin_prac_Flanker
    begin_prac_Flanker.keys = []
    begin_prac_Flanker.rt = []
    _begin_prac_Flanker_allKeys = []
    # Run 'Begin Routine' code from runningClock_Flanker
    runningClock.reset()
    # store start times for prac_instructions_Flanker
    prac_instructions_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    prac_instructions_Flanker.tStart = globalClock.getTime(format='float')
    prac_instructions_Flanker.status = STARTED
    prac_instructions_Flanker.maxDuration = None
    # keep track of which components have finished
    prac_instructions_FlankerComponents = prac_instructions_Flanker.components
    for thisComponent in prac_instructions_Flanker.components:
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
    
    # --- Run Routine "prac_instructions_Flanker" ---
    thisExp.currentRoutine = prac_instructions_Flanker
    prac_instructions_Flanker.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *prac_instructions1_Flanker* updates
        
        # if prac_instructions1_Flanker is starting this frame...
        if prac_instructions1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions1_Flanker.frameNStart = frameN  # exact frame index
            prac_instructions1_Flanker.tStart = t  # local t and not account for scr refresh
            prac_instructions1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions1_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions1_Flanker.status = STARTED
            prac_instructions1_Flanker.setAutoDraw(True)
        
        # if prac_instructions1_Flanker is active this frame...
        if prac_instructions1_Flanker.status == STARTED:
            # update params
            pass
        
        # *prac_instructions2_Flanker* updates
        
        # if prac_instructions2_Flanker is starting this frame...
        if prac_instructions2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions2_Flanker.frameNStart = frameN  # exact frame index
            prac_instructions2_Flanker.tStart = t  # local t and not account for scr refresh
            prac_instructions2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions2_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions2_Flanker.status = STARTED
            prac_instructions2_Flanker.setAutoDraw(True)
        
        # if prac_instructions2_Flanker is active this frame...
        if prac_instructions2_Flanker.status == STARTED:
            # update params
            pass
        
        # *prac_instructions3_Flanker* updates
        
        # if prac_instructions3_Flanker is starting this frame...
        if prac_instructions3_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions3_Flanker.frameNStart = frameN  # exact frame index
            prac_instructions3_Flanker.tStart = t  # local t and not account for scr refresh
            prac_instructions3_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions3_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions3_Flanker.status = STARTED
            prac_instructions3_Flanker.setAutoDraw(True)
        
        # if prac_instructions3_Flanker is active this frame...
        if prac_instructions3_Flanker.status == STARTED:
            # update params
            pass
        
        # *prac_instructions4_Flanker* updates
        
        # if prac_instructions4_Flanker is starting this frame...
        if prac_instructions4_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions4_Flanker.frameNStart = frameN  # exact frame index
            prac_instructions4_Flanker.tStart = t  # local t and not account for scr refresh
            prac_instructions4_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions4_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions4_Flanker.status = STARTED
            prac_instructions4_Flanker.setAutoDraw(True)
        
        # if prac_instructions4_Flanker is active this frame...
        if prac_instructions4_Flanker.status == STARTED:
            # update params
            pass
        
        # *prac_instructions5_Flanker* updates
        
        # if prac_instructions5_Flanker is starting this frame...
        if prac_instructions5_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions5_Flanker.frameNStart = frameN  # exact frame index
            prac_instructions5_Flanker.tStart = t  # local t and not account for scr refresh
            prac_instructions5_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions5_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions5_Flanker.status = STARTED
            prac_instructions5_Flanker.setAutoDraw(True)
        
        # if prac_instructions5_Flanker is active this frame...
        if prac_instructions5_Flanker.status == STARTED:
            # update params
            pass
        
        # *prac_instructions6_Flanker* updates
        
        # if prac_instructions6_Flanker is starting this frame...
        if prac_instructions6_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions6_Flanker.frameNStart = frameN  # exact frame index
            prac_instructions6_Flanker.tStart = t  # local t and not account for scr refresh
            prac_instructions6_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions6_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions6_Flanker.status = STARTED
            prac_instructions6_Flanker.setAutoDraw(True)
        
        # if prac_instructions6_Flanker is active this frame...
        if prac_instructions6_Flanker.status == STARTED:
            # update params
            pass
        
        # *prac_example_stim1_Flanker* updates
        
        # if prac_example_stim1_Flanker is starting this frame...
        if prac_example_stim1_Flanker.status == NOT_STARTED and t >= 0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_stim1_Flanker.frameNStart = frameN  # exact frame index
            prac_example_stim1_Flanker.tStart = t  # local t and not account for scr refresh
            prac_example_stim1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_stim1_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_stim1_Flanker.status = STARTED
            prac_example_stim1_Flanker.setAutoDraw(True)
        
        # if prac_example_stim1_Flanker is active this frame...
        if prac_example_stim1_Flanker.status == STARTED:
            # update params
            pass
        
        # *prac_example_resp1_Flanker* updates
        
        # if prac_example_resp1_Flanker is starting this frame...
        if prac_example_resp1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_resp1_Flanker.frameNStart = frameN  # exact frame index
            prac_example_resp1_Flanker.tStart = t  # local t and not account for scr refresh
            prac_example_resp1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_resp1_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_resp1_Flanker.status = STARTED
            prac_example_resp1_Flanker.setAutoDraw(True)
        
        # if prac_example_resp1_Flanker is active this frame...
        if prac_example_resp1_Flanker.status == STARTED:
            # update params
            pass
        
        # *prac_example_resp2_Flanker* updates
        
        # if prac_example_resp2_Flanker is starting this frame...
        if prac_example_resp2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_resp2_Flanker.frameNStart = frameN  # exact frame index
            prac_example_resp2_Flanker.tStart = t  # local t and not account for scr refresh
            prac_example_resp2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_resp2_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_resp2_Flanker.status = STARTED
            prac_example_resp2_Flanker.setAutoDraw(True)
        
        # if prac_example_resp2_Flanker is active this frame...
        if prac_example_resp2_Flanker.status == STARTED:
            # update params
            pass
        
        # *prac_example_feedback1_Flanker* updates
        
        # if prac_example_feedback1_Flanker is starting this frame...
        if prac_example_feedback1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_feedback1_Flanker.frameNStart = frameN  # exact frame index
            prac_example_feedback1_Flanker.tStart = t  # local t and not account for scr refresh
            prac_example_feedback1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_feedback1_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_feedback1_Flanker.status = STARTED
            prac_example_feedback1_Flanker.setAutoDraw(True)
        
        # if prac_example_feedback1_Flanker is active this frame...
        if prac_example_feedback1_Flanker.status == STARTED:
            # update params
            pass
        
        # *prac_example_feedback2_Flanker* updates
        
        # if prac_example_feedback2_Flanker is starting this frame...
        if prac_example_feedback2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_feedback2_Flanker.frameNStart = frameN  # exact frame index
            prac_example_feedback2_Flanker.tStart = t  # local t and not account for scr refresh
            prac_example_feedback2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_feedback2_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_feedback2_Flanker.status = STARTED
            prac_example_feedback2_Flanker.setAutoDraw(True)
        
        # if prac_example_feedback2_Flanker is active this frame...
        if prac_example_feedback2_Flanker.status == STARTED:
            # update params
            pass
        
        # *begin_prac_Flanker* updates
        
        # if begin_prac_Flanker is starting this frame...
        if begin_prac_Flanker.status == NOT_STARTED and t >= 3-frameTolerance:
            # keep track of start time/frame for later
            begin_prac_Flanker.frameNStart = frameN  # exact frame index
            begin_prac_Flanker.tStart = t  # local t and not account for scr refresh
            begin_prac_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(begin_prac_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            begin_prac_Flanker.status = STARTED
            # keyboard checking is just starting
            begin_prac_Flanker.clock.reset()  # now t=0
        if begin_prac_Flanker.status == STARTED:
            theseKeys = begin_prac_Flanker.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _begin_prac_Flanker_allKeys.extend(theseKeys)
            if len(_begin_prac_Flanker_allKeys):
                begin_prac_Flanker.keys = _begin_prac_Flanker_allKeys[-1].name  # just the last key pressed
                begin_prac_Flanker.rt = _begin_prac_Flanker_allKeys[-1].rt
                begin_prac_Flanker.duration = _begin_prac_Flanker_allKeys[-1].duration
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
                currentRoutine=prac_instructions_Flanker,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            prac_instructions_Flanker.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if prac_instructions_Flanker.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in prac_instructions_Flanker.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "prac_instructions_Flanker" ---
    for thisComponent in prac_instructions_Flanker.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for prac_instructions_Flanker
    prac_instructions_Flanker.tStop = globalClock.getTime(format='float')
    prac_instructions_Flanker.tStopRefresh = tThisFlipGlobal
    thisExp.nextEntry()
    # the Routine "prac_instructions_Flanker" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    prac_repeat_Flanker = data.TrialHandler2(
        name='prac_repeat_Flanker',
        nReps=999.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(prac_repeat_Flanker)  # add the loop to the experiment
    thisPrac_repeat_Flanker = prac_repeat_Flanker.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisPrac_repeat_Flanker.rgb)
    if thisPrac_repeat_Flanker != None:
        for paramName in thisPrac_repeat_Flanker:
            globals()[paramName] = thisPrac_repeat_Flanker[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisPrac_repeat_Flanker in prac_repeat_Flanker:
        prac_repeat_Flanker.status = STARTED
        if hasattr(thisPrac_repeat_Flanker, 'status'):
            thisPrac_repeat_Flanker.status = STARTED
        currentLoop = prac_repeat_Flanker
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisPrac_repeat_Flanker.rgb)
        if thisPrac_repeat_Flanker != None:
            for paramName in thisPrac_repeat_Flanker:
                globals()[paramName] = thisPrac_repeat_Flanker[paramName]
        
        # --- Prepare to start Routine "prac_countdown_Flanker" ---
        # create an object to store info about Routine prac_countdown_Flanker
        prac_countdown_Flanker = data.Routine(
            name='prac_countdown_Flanker',
            components=[pracCount3_Flanker, pracCount2_Flanker, pracCount1_Flanker, pracCount_heading_Flanker],
        )
        prac_countdown_Flanker.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from skipCode2_Flanker
        if skipFlanker == True:
            prac_repeat_Flanker.finished = True
            continueRoutine = False
        # Run 'Begin Routine' code from TrackPracReps_Flanker
        PracRepeats += 1
        
        # store start times for prac_countdown_Flanker
        prac_countdown_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        prac_countdown_Flanker.tStart = globalClock.getTime(format='float')
        prac_countdown_Flanker.status = STARTED
        prac_countdown_Flanker.maxDuration = None
        # keep track of which components have finished
        prac_countdown_FlankerComponents = prac_countdown_Flanker.components
        for thisComponent in prac_countdown_Flanker.components:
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
        
        # --- Run Routine "prac_countdown_Flanker" ---
        thisExp.currentRoutine = prac_countdown_Flanker
        prac_countdown_Flanker.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 3.0:
            # if trial has changed, end Routine now
            if hasattr(thisPrac_repeat_Flanker, 'status') and thisPrac_repeat_Flanker.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *pracCount3_Flanker* updates
            
            # if pracCount3_Flanker is starting this frame...
            if pracCount3_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                pracCount3_Flanker.frameNStart = frameN  # exact frame index
                pracCount3_Flanker.tStart = t  # local t and not account for scr refresh
                pracCount3_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount3_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount3_Flanker.status = STARTED
                pracCount3_Flanker.setAutoDraw(True)
            
            # if pracCount3_Flanker is active this frame...
            if pracCount3_Flanker.status == STARTED:
                # update params
                pass
            
            # if pracCount3_Flanker is stopping this frame...
            if pracCount3_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount3_Flanker.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount3_Flanker.tStop = t  # not accounting for scr refresh
                    pracCount3_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount3_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount3_Flanker.status = FINISHED
                    pracCount3_Flanker.setAutoDraw(False)
            
            # *pracCount2_Flanker* updates
            
            # if pracCount2_Flanker is starting this frame...
            if pracCount2_Flanker.status == NOT_STARTED and t >= 1.0-frameTolerance:
                # keep track of start time/frame for later
                pracCount2_Flanker.frameNStart = frameN  # exact frame index
                pracCount2_Flanker.tStart = t  # local t and not account for scr refresh
                pracCount2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount2_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount2_Flanker.status = STARTED
                pracCount2_Flanker.setAutoDraw(True)
            
            # if pracCount2_Flanker is active this frame...
            if pracCount2_Flanker.status == STARTED:
                # update params
                pass
            
            # if pracCount2_Flanker is stopping this frame...
            if pracCount2_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount2_Flanker.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount2_Flanker.tStop = t  # not accounting for scr refresh
                    pracCount2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount2_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount2_Flanker.status = FINISHED
                    pracCount2_Flanker.setAutoDraw(False)
            
            # *pracCount1_Flanker* updates
            
            # if pracCount1_Flanker is starting this frame...
            if pracCount1_Flanker.status == NOT_STARTED and t >= 2-frameTolerance:
                # keep track of start time/frame for later
                pracCount1_Flanker.frameNStart = frameN  # exact frame index
                pracCount1_Flanker.tStart = t  # local t and not account for scr refresh
                pracCount1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount1_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount1_Flanker.status = STARTED
                pracCount1_Flanker.setAutoDraw(True)
            
            # if pracCount1_Flanker is active this frame...
            if pracCount1_Flanker.status == STARTED:
                # update params
                pass
            
            # if pracCount1_Flanker is stopping this frame...
            if pracCount1_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount1_Flanker.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount1_Flanker.tStop = t  # not accounting for scr refresh
                    pracCount1_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount1_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount1_Flanker.status = FINISHED
                    pracCount1_Flanker.setAutoDraw(False)
            
            # *pracCount_heading_Flanker* updates
            
            # if pracCount_heading_Flanker is starting this frame...
            if pracCount_heading_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                pracCount_heading_Flanker.frameNStart = frameN  # exact frame index
                pracCount_heading_Flanker.tStart = t  # local t and not account for scr refresh
                pracCount_heading_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount_heading_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount_heading_Flanker.status = STARTED
                pracCount_heading_Flanker.setAutoDraw(True)
            
            # if pracCount_heading_Flanker is active this frame...
            if pracCount_heading_Flanker.status == STARTED:
                # update params
                pass
            
            # if pracCount_heading_Flanker is stopping this frame...
            if pracCount_heading_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount_heading_Flanker.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount_heading_Flanker.tStop = t  # not accounting for scr refresh
                    pracCount_heading_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount_heading_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount_heading_Flanker.status = FINISHED
                    pracCount_heading_Flanker.setAutoDraw(False)
            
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
                    currentRoutine=prac_countdown_Flanker,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                prac_countdown_Flanker.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if prac_countdown_Flanker.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in prac_countdown_Flanker.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "prac_countdown_Flanker" ---
        for thisComponent in prac_countdown_Flanker.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for prac_countdown_Flanker
        prac_countdown_Flanker.tStop = globalClock.getTime(format='float')
        prac_countdown_Flanker.tStopRefresh = tThisFlipGlobal
        # Run 'End Routine' code from trialClock_Flanker
        trialClock.reset()
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if prac_countdown_Flanker.maxDurationReached:
            routineTimer.addTime(-prac_countdown_Flanker.maxDuration)
        elif prac_countdown_Flanker.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-3.000000)
        
        # set up handler to look after randomisation of conditions etc
        practice_loop_Flanker = data.TrialHandler2(
            name='practice_loop_Flanker',
            nReps=999.0, 
            method='random', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=data.importConditions('stim/stim_sheet_Flanker.xlsx'), 
            seed=None, 
            isTrials=True, 
        )
        thisExp.addLoop(practice_loop_Flanker)  # add the loop to the experiment
        thisPractice_loop_Flanker = practice_loop_Flanker.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisPractice_loop_Flanker.rgb)
        if thisPractice_loop_Flanker != None:
            for paramName in thisPractice_loop_Flanker:
                globals()[paramName] = thisPractice_loop_Flanker[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisPractice_loop_Flanker in practice_loop_Flanker:
            practice_loop_Flanker.status = STARTED
            if hasattr(thisPractice_loop_Flanker, 'status'):
                thisPractice_loop_Flanker.status = STARTED
            currentLoop = practice_loop_Flanker
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisPractice_loop_Flanker.rgb)
            if thisPractice_loop_Flanker != None:
                for paramName in thisPractice_loop_Flanker:
                    globals()[paramName] = thisPractice_loop_Flanker[paramName]
            
            # --- Prepare to start Routine "prac_trials_Flanker" ---
            # create an object to store info about Routine prac_trials_Flanker
            prac_trials_Flanker = data.Routine(
                name='prac_trials_Flanker',
                components=[prac_stim_Flanker, prac_resp1_Flanker, prac_resp2_Flanker, prac_resp_Flanker, prac_score_heading_Flanker, prac_score_value_Flanker, prac_time_remaining1_Flanker],
            )
            prac_trials_Flanker.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from skipCode3_Flanker
            if skipFlanker == True:
                practice_loop_Flanker.finished = True
                continueRoutine = False
            prac_stim_Flanker.setImage(stim)
            prac_resp1_Flanker.setImage(resp1)
            prac_resp2_Flanker.setImage(resp2)
            # create starting attributes for prac_resp_Flanker
            prac_resp_Flanker.keys = []
            prac_resp_Flanker.rt = []
            _prac_resp_Flanker_allKeys = []
            prac_score_value_Flanker.setText(score)
            # Run 'Begin Routine' code from time_out_code_Flanker
            time_out = 0
            # store start times for prac_trials_Flanker
            prac_trials_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            prac_trials_Flanker.tStart = globalClock.getTime(format='float')
            prac_trials_Flanker.status = STARTED
            prac_trials_Flanker.maxDuration = prac_timeLimit
            # keep track of which components have finished
            prac_trials_FlankerComponents = prac_trials_Flanker.components
            for thisComponent in prac_trials_Flanker.components:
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
            
            # --- Run Routine "prac_trials_Flanker" ---
            thisExp.currentRoutine = prac_trials_Flanker
            prac_trials_Flanker.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop_Flanker, 'status') and thisPractice_loop_Flanker.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # is it time to end the Routine? (based on local clock)
                if tThisFlip > prac_trials_Flanker.maxDuration-frameTolerance:
                    prac_trials_Flanker.maxDurationReached = True
                    continueRoutine = False
                # Run 'Each Frame' code from prac_timer_Flanker
                if trialClock.getTime() > prac_time:
                    continueRoutine = False
                    practice_loop_Flanker.finished = True
                
                # Time progress bar
                timeRemaining = 1 - (trialClock.getTime() / prac_time)
                if timeRemaining < 0:
                    timeRemaining = 0
                
                # *prac_stim_Flanker* updates
                
                # if prac_stim_Flanker is starting this frame...
                if prac_stim_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_stim_Flanker.frameNStart = frameN  # exact frame index
                    prac_stim_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_stim_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_stim_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_stim_Flanker.status = STARTED
                    prac_stim_Flanker.setAutoDraw(True)
                
                # if prac_stim_Flanker is active this frame...
                if prac_stim_Flanker.status == STARTED:
                    # update params
                    pass
                
                # *prac_resp1_Flanker* updates
                
                # if prac_resp1_Flanker is starting this frame...
                if prac_resp1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp1_Flanker.frameNStart = frameN  # exact frame index
                    prac_resp1_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_resp1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp1_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp1_Flanker.status = STARTED
                    prac_resp1_Flanker.setAutoDraw(True)
                
                # if prac_resp1_Flanker is active this frame...
                if prac_resp1_Flanker.status == STARTED:
                    # update params
                    pass
                
                # *prac_resp2_Flanker* updates
                
                # if prac_resp2_Flanker is starting this frame...
                if prac_resp2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp2_Flanker.frameNStart = frameN  # exact frame index
                    prac_resp2_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_resp2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp2_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp2_Flanker.status = STARTED
                    prac_resp2_Flanker.setAutoDraw(True)
                
                # if prac_resp2_Flanker is active this frame...
                if prac_resp2_Flanker.status == STARTED:
                    # update params
                    pass
                
                # *prac_resp_Flanker* updates
                
                # if prac_resp_Flanker is starting this frame...
                if prac_resp_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp_Flanker.frameNStart = frameN  # exact frame index
                    prac_resp_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_resp_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp_Flanker.status = STARTED
                    # keyboard checking is just starting
                    prac_resp_Flanker.clock.reset()  # now t=0
                if prac_resp_Flanker.status == STARTED:
                    theseKeys = prac_resp_Flanker.getKeys(keyList=['q','p'], ignoreKeys=["escape"], waitRelease=False)
                    _prac_resp_Flanker_allKeys.extend(theseKeys)
                    if len(_prac_resp_Flanker_allKeys):
                        prac_resp_Flanker.keys = _prac_resp_Flanker_allKeys[-1].name  # just the last key pressed
                        prac_resp_Flanker.rt = _prac_resp_Flanker_allKeys[-1].rt
                        prac_resp_Flanker.duration = _prac_resp_Flanker_allKeys[-1].duration
                        # a response ends the routine
                        continueRoutine = False
                
                # *prac_score_heading_Flanker* updates
                
                # if prac_score_heading_Flanker is starting this frame...
                if prac_score_heading_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_heading_Flanker.frameNStart = frameN  # exact frame index
                    prac_score_heading_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_score_heading_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_heading_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_heading_Flanker.status = STARTED
                    prac_score_heading_Flanker.setAutoDraw(True)
                
                # if prac_score_heading_Flanker is active this frame...
                if prac_score_heading_Flanker.status == STARTED:
                    # update params
                    pass
                
                # *prac_score_value_Flanker* updates
                
                # if prac_score_value_Flanker is starting this frame...
                if prac_score_value_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_value_Flanker.frameNStart = frameN  # exact frame index
                    prac_score_value_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_score_value_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_value_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_value_Flanker.status = STARTED
                    prac_score_value_Flanker.setAutoDraw(True)
                
                # if prac_score_value_Flanker is active this frame...
                if prac_score_value_Flanker.status == STARTED:
                    # update params
                    pass
                
                # *prac_time_remaining1_Flanker* updates
                
                # if prac_time_remaining1_Flanker is starting this frame...
                if prac_time_remaining1_Flanker.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_time_remaining1_Flanker.frameNStart = frameN  # exact frame index
                    prac_time_remaining1_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_time_remaining1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_time_remaining1_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_time_remaining1_Flanker.status = STARTED
                    prac_time_remaining1_Flanker.setAutoDraw(True)
                
                # if prac_time_remaining1_Flanker is active this frame...
                if prac_time_remaining1_Flanker.status == STARTED:
                    # update params
                    prac_time_remaining1_Flanker.setProgress(timeRemaining, log=False)
                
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
                        currentRoutine=prac_trials_Flanker,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    prac_trials_Flanker.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if prac_trials_Flanker.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in prac_trials_Flanker.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "prac_trials_Flanker" ---
            for thisComponent in prac_trials_Flanker.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for prac_trials_Flanker
            prac_trials_Flanker.tStop = globalClock.getTime(format='float')
            prac_trials_Flanker.tStopRefresh = tThisFlipGlobal
            # Run 'End Routine' code from time_out_code_Flanker
            if not prac_resp_Flanker.keys:
                time_out = 1 #Timed out
            else:
                time_out = 0
            # the Routine "prac_trials_Flanker" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "tooSlow_Flanker" ---
            # create an object to store info about Routine tooSlow_Flanker
            tooSlow_Flanker = data.Routine(
                name='tooSlow_Flanker',
                components=[go_faster_Flanker, timeOut_score_Flanker, prac_time_remaining2_Flanker, prac_score_heading2_Flanker, prac_score_value2_Flanker],
            )
            tooSlow_Flanker.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from timeOut_score_data_Flanker
            RESP = prac_resp_Flanker.keys
            RT = prac_resp_Flanker.rt
            
            if trialClock.getTime() <= prac_time and time_out == 1:
                # Play SFX
                incorrect_sound.setVolume(1)
                incorrect_sound.play()
                # Set values
                ACC = 0
                score -= 1
                # Save data
                thisExp.addData("RESP",RESP)
                thisExp.addData("RT",RT)
                thisExp.addData("Timed Out", time_out)
                thisExp.addData("Score",score)
                thisExp.addData("ACC",ACC)
                thisExp.addData("PRACRIT","Prac")
                thisExp.addData("Task","Flanker")
            prac_score_value2_Flanker.setText(score)
            # store start times for tooSlow_Flanker
            tooSlow_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            tooSlow_Flanker.tStart = globalClock.getTime(format='float')
            tooSlow_Flanker.status = STARTED
            tooSlow_Flanker.maxDuration = None
            # skip Routine tooSlow_Flanker if its 'Skip if' condition is True
            tooSlow_Flanker.skipped = continueRoutine and not (time_out == 0)
            continueRoutine = tooSlow_Flanker.skipped
            # keep track of which components have finished
            tooSlow_FlankerComponents = tooSlow_Flanker.components
            for thisComponent in tooSlow_Flanker.components:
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
            
            # --- Run Routine "tooSlow_Flanker" ---
            thisExp.currentRoutine = tooSlow_Flanker
            tooSlow_Flanker.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 1.0:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop_Flanker, 'status') and thisPractice_loop_Flanker.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *go_faster_Flanker* updates
                
                # if go_faster_Flanker is starting this frame...
                if go_faster_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    go_faster_Flanker.frameNStart = frameN  # exact frame index
                    go_faster_Flanker.tStart = t  # local t and not account for scr refresh
                    go_faster_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(go_faster_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    go_faster_Flanker.status = STARTED
                    go_faster_Flanker.setAutoDraw(True)
                
                # if go_faster_Flanker is active this frame...
                if go_faster_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if go_faster_Flanker is stopping this frame...
                if go_faster_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > go_faster_Flanker.tStartRefresh + 1.0-frameTolerance:
                        # keep track of stop time/frame for later
                        go_faster_Flanker.tStop = t  # not accounting for scr refresh
                        go_faster_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        go_faster_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        go_faster_Flanker.status = FINISHED
                        go_faster_Flanker.setAutoDraw(False)
                
                # *timeOut_score_Flanker* updates
                
                # if timeOut_score_Flanker is starting this frame...
                if timeOut_score_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    timeOut_score_Flanker.frameNStart = frameN  # exact frame index
                    timeOut_score_Flanker.tStart = t  # local t and not account for scr refresh
                    timeOut_score_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(timeOut_score_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    timeOut_score_Flanker.status = STARTED
                    timeOut_score_Flanker.setAutoDraw(True)
                
                # if timeOut_score_Flanker is active this frame...
                if timeOut_score_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if timeOut_score_Flanker is stopping this frame...
                if timeOut_score_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > timeOut_score_Flanker.tStartRefresh + 1.0-frameTolerance:
                        # keep track of stop time/frame for later
                        timeOut_score_Flanker.tStop = t  # not accounting for scr refresh
                        timeOut_score_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        timeOut_score_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        timeOut_score_Flanker.status = FINISHED
                        timeOut_score_Flanker.setAutoDraw(False)
                # Run 'Each Frame' code from prac_timer2_Flanker
                if trialClock.getTime() > prac_time:
                    continueRoutine = False
                    practice_loop_Flanker.finished = True
                
                # Time progress bar
                timeRemaining = 1 - (trialClock.getTime() / prac_time)
                if timeRemaining < 0:
                    timeRemaining = 0
                
                # *prac_time_remaining2_Flanker* updates
                
                # if prac_time_remaining2_Flanker is starting this frame...
                if prac_time_remaining2_Flanker.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_time_remaining2_Flanker.frameNStart = frameN  # exact frame index
                    prac_time_remaining2_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_time_remaining2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_time_remaining2_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_time_remaining2_Flanker.status = STARTED
                    prac_time_remaining2_Flanker.setAutoDraw(True)
                
                # if prac_time_remaining2_Flanker is active this frame...
                if prac_time_remaining2_Flanker.status == STARTED:
                    # update params
                    prac_time_remaining2_Flanker.setProgress(timeRemaining, log=False)
                
                # if prac_time_remaining2_Flanker is stopping this frame...
                if prac_time_remaining2_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_time_remaining2_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_time_remaining2_Flanker.tStop = t  # not accounting for scr refresh
                        prac_time_remaining2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_time_remaining2_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_time_remaining2_Flanker.status = FINISHED
                        prac_time_remaining2_Flanker.setAutoDraw(False)
                
                # *prac_score_heading2_Flanker* updates
                
                # if prac_score_heading2_Flanker is starting this frame...
                if prac_score_heading2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_heading2_Flanker.frameNStart = frameN  # exact frame index
                    prac_score_heading2_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_score_heading2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_heading2_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_heading2_Flanker.status = STARTED
                    prac_score_heading2_Flanker.setAutoDraw(True)
                
                # if prac_score_heading2_Flanker is active this frame...
                if prac_score_heading2_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_heading2_Flanker is stopping this frame...
                if prac_score_heading2_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_heading2_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_heading2_Flanker.tStop = t  # not accounting for scr refresh
                        prac_score_heading2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_heading2_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_heading2_Flanker.status = FINISHED
                        prac_score_heading2_Flanker.setAutoDraw(False)
                
                # *prac_score_value2_Flanker* updates
                
                # if prac_score_value2_Flanker is starting this frame...
                if prac_score_value2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_value2_Flanker.frameNStart = frameN  # exact frame index
                    prac_score_value2_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_score_value2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_value2_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_value2_Flanker.status = STARTED
                    prac_score_value2_Flanker.setAutoDraw(True)
                
                # if prac_score_value2_Flanker is active this frame...
                if prac_score_value2_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_value2_Flanker is stopping this frame...
                if prac_score_value2_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_value2_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_value2_Flanker.tStop = t  # not accounting for scr refresh
                        prac_score_value2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_value2_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_value2_Flanker.status = FINISHED
                        prac_score_value2_Flanker.setAutoDraw(False)
                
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
                        currentRoutine=tooSlow_Flanker,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    tooSlow_Flanker.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if tooSlow_Flanker.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in tooSlow_Flanker.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "tooSlow_Flanker" ---
            for thisComponent in tooSlow_Flanker.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for tooSlow_Flanker
            tooSlow_Flanker.tStop = globalClock.getTime(format='float')
            tooSlow_Flanker.tStopRefresh = tThisFlipGlobal
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if tooSlow_Flanker.maxDurationReached:
                routineTimer.addTime(-tooSlow_Flanker.maxDuration)
            elif tooSlow_Flanker.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-1.000000)
            
            # --- Prepare to start Routine "prac_feedback_Flanker" ---
            # create an object to store info about Routine prac_feedback_Flanker
            prac_feedback_Flanker = data.Routine(
                name='prac_feedback_Flanker',
                components=[prac_stim_feedback_Flanker, prac_resp1_feedback_Flanker, prac_resp2_feedback_Flanker, prac_feedback_text_Flanker, prac_feedback_text2_Flanker, prac_feedback1_Flanker, prac_feedback2_Flanker, prac_score_heading3_Flanker, prac_score_value3_Flanker, prac_time_remaining3_Flanker],
            )
            prac_feedback_Flanker.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            prac_stim_feedback_Flanker.setImage(stim)
            prac_resp1_feedback_Flanker.setImage(resp1)
            prac_resp2_feedback_Flanker.setImage(resp2)
            # Run 'Begin Routine' code from prac_feedback_data_Flanker
            # Determine feedback
            RESP = prac_resp_Flanker.keys
            RT = prac_resp_Flanker.rt
            Trial += 1
            
            if trialClock.getTime() <= prac_time and time_out == 0:
                thisExp.addData("RESP",RESP)
                thisExp.addData("RT",RT)
                thisExp.addData("Timed Out", time_out)
                if RESP == CRESP:
                    ACC = 1
                    feedback_txt = "Correct!"
                    score += 1
                    score_feedback = "Score +1"
                    correct_sound.setVolume(1)
                    correct_sound.play()
                else:
                    ACC = 0
                    feedback_txt = "Incorrect!"
                    score -= 1
                    score_feedback = "Score -1"
                    incorrect_sound.setVolume(1)
                    incorrect_sound.play()
            
            if trialClock.getTime() <= prac_time:
                thisExp.addData("Trial",Trial)
            prac_feedback_text_Flanker.setText(feedback_txt)
            prac_feedback_text2_Flanker.setText(score_feedback)
            prac_feedback1_Flanker.setImage(feedback1)
            prac_feedback2_Flanker.setImage(feedback2)
            prac_score_value3_Flanker.setText(score)
            # store start times for prac_feedback_Flanker
            prac_feedback_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            prac_feedback_Flanker.tStart = globalClock.getTime(format='float')
            prac_feedback_Flanker.status = STARTED
            prac_feedback_Flanker.maxDuration = None
            # skip Routine prac_feedback_Flanker if its 'Skip if' condition is True
            prac_feedback_Flanker.skipped = continueRoutine and not (time_out == 1)
            continueRoutine = prac_feedback_Flanker.skipped
            # keep track of which components have finished
            prac_feedback_FlankerComponents = prac_feedback_Flanker.components
            for thisComponent in prac_feedback_Flanker.components:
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
            
            # --- Run Routine "prac_feedback_Flanker" ---
            thisExp.currentRoutine = prac_feedback_Flanker
            prac_feedback_Flanker.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 1.0:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop_Flanker, 'status') and thisPractice_loop_Flanker.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from prac_timer3_Flanker
                if trialClock.getTime() > prac_time:
                    continueRoutine = False
                    practice_loop_Flanker.finished = True
                
                # Time progress bar
                timeRemaining = 1 - (trialClock.getTime() / prac_time)
                if timeRemaining < 0:
                    timeRemaining = 0
                
                # *prac_stim_feedback_Flanker* updates
                
                # if prac_stim_feedback_Flanker is starting this frame...
                if prac_stim_feedback_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_stim_feedback_Flanker.frameNStart = frameN  # exact frame index
                    prac_stim_feedback_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_stim_feedback_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_stim_feedback_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_stim_feedback_Flanker.status = STARTED
                    prac_stim_feedback_Flanker.setAutoDraw(True)
                
                # if prac_stim_feedback_Flanker is active this frame...
                if prac_stim_feedback_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if prac_stim_feedback_Flanker is stopping this frame...
                if prac_stim_feedback_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_stim_feedback_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_stim_feedback_Flanker.tStop = t  # not accounting for scr refresh
                        prac_stim_feedback_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_stim_feedback_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_stim_feedback_Flanker.status = FINISHED
                        prac_stim_feedback_Flanker.setAutoDraw(False)
                
                # *prac_resp1_feedback_Flanker* updates
                
                # if prac_resp1_feedback_Flanker is starting this frame...
                if prac_resp1_feedback_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp1_feedback_Flanker.frameNStart = frameN  # exact frame index
                    prac_resp1_feedback_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_resp1_feedback_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp1_feedback_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp1_feedback_Flanker.status = STARTED
                    prac_resp1_feedback_Flanker.setAutoDraw(True)
                
                # if prac_resp1_feedback_Flanker is active this frame...
                if prac_resp1_feedback_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if prac_resp1_feedback_Flanker is stopping this frame...
                if prac_resp1_feedback_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_resp1_feedback_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_resp1_feedback_Flanker.tStop = t  # not accounting for scr refresh
                        prac_resp1_feedback_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_resp1_feedback_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_resp1_feedback_Flanker.status = FINISHED
                        prac_resp1_feedback_Flanker.setAutoDraw(False)
                
                # *prac_resp2_feedback_Flanker* updates
                
                # if prac_resp2_feedback_Flanker is starting this frame...
                if prac_resp2_feedback_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp2_feedback_Flanker.frameNStart = frameN  # exact frame index
                    prac_resp2_feedback_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_resp2_feedback_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp2_feedback_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp2_feedback_Flanker.status = STARTED
                    prac_resp2_feedback_Flanker.setAutoDraw(True)
                
                # if prac_resp2_feedback_Flanker is active this frame...
                if prac_resp2_feedback_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if prac_resp2_feedback_Flanker is stopping this frame...
                if prac_resp2_feedback_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_resp2_feedback_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_resp2_feedback_Flanker.tStop = t  # not accounting for scr refresh
                        prac_resp2_feedback_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_resp2_feedback_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_resp2_feedback_Flanker.status = FINISHED
                        prac_resp2_feedback_Flanker.setAutoDraw(False)
                
                # *prac_feedback_text_Flanker* updates
                
                # if prac_feedback_text_Flanker is starting this frame...
                if prac_feedback_text_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback_text_Flanker.frameNStart = frameN  # exact frame index
                    prac_feedback_text_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_feedback_text_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback_text_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback_text_Flanker.status = STARTED
                    prac_feedback_text_Flanker.setAutoDraw(True)
                
                # if prac_feedback_text_Flanker is active this frame...
                if prac_feedback_text_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback_text_Flanker is stopping this frame...
                if prac_feedback_text_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback_text_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback_text_Flanker.tStop = t  # not accounting for scr refresh
                        prac_feedback_text_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback_text_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback_text_Flanker.status = FINISHED
                        prac_feedback_text_Flanker.setAutoDraw(False)
                
                # *prac_feedback_text2_Flanker* updates
                
                # if prac_feedback_text2_Flanker is starting this frame...
                if prac_feedback_text2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback_text2_Flanker.frameNStart = frameN  # exact frame index
                    prac_feedback_text2_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_feedback_text2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback_text2_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback_text2_Flanker.status = STARTED
                    prac_feedback_text2_Flanker.setAutoDraw(True)
                
                # if prac_feedback_text2_Flanker is active this frame...
                if prac_feedback_text2_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback_text2_Flanker is stopping this frame...
                if prac_feedback_text2_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback_text2_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback_text2_Flanker.tStop = t  # not accounting for scr refresh
                        prac_feedback_text2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback_text2_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback_text2_Flanker.status = FINISHED
                        prac_feedback_text2_Flanker.setAutoDraw(False)
                
                # *prac_feedback1_Flanker* updates
                
                # if prac_feedback1_Flanker is starting this frame...
                if prac_feedback1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback1_Flanker.frameNStart = frameN  # exact frame index
                    prac_feedback1_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_feedback1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback1_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback1_Flanker.status = STARTED
                    prac_feedback1_Flanker.setAutoDraw(True)
                
                # if prac_feedback1_Flanker is active this frame...
                if prac_feedback1_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback1_Flanker is stopping this frame...
                if prac_feedback1_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback1_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback1_Flanker.tStop = t  # not accounting for scr refresh
                        prac_feedback1_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback1_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback1_Flanker.status = FINISHED
                        prac_feedback1_Flanker.setAutoDraw(False)
                
                # *prac_feedback2_Flanker* updates
                
                # if prac_feedback2_Flanker is starting this frame...
                if prac_feedback2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback2_Flanker.frameNStart = frameN  # exact frame index
                    prac_feedback2_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_feedback2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback2_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback2_Flanker.status = STARTED
                    prac_feedback2_Flanker.setAutoDraw(True)
                
                # if prac_feedback2_Flanker is active this frame...
                if prac_feedback2_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback2_Flanker is stopping this frame...
                if prac_feedback2_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback2_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback2_Flanker.tStop = t  # not accounting for scr refresh
                        prac_feedback2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback2_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback2_Flanker.status = FINISHED
                        prac_feedback2_Flanker.setAutoDraw(False)
                
                # *prac_score_heading3_Flanker* updates
                
                # if prac_score_heading3_Flanker is starting this frame...
                if prac_score_heading3_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_heading3_Flanker.frameNStart = frameN  # exact frame index
                    prac_score_heading3_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_score_heading3_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_heading3_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_heading3_Flanker.status = STARTED
                    prac_score_heading3_Flanker.setAutoDraw(True)
                
                # if prac_score_heading3_Flanker is active this frame...
                if prac_score_heading3_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_heading3_Flanker is stopping this frame...
                if prac_score_heading3_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_heading3_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_heading3_Flanker.tStop = t  # not accounting for scr refresh
                        prac_score_heading3_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_heading3_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_heading3_Flanker.status = FINISHED
                        prac_score_heading3_Flanker.setAutoDraw(False)
                
                # *prac_score_value3_Flanker* updates
                
                # if prac_score_value3_Flanker is starting this frame...
                if prac_score_value3_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_value3_Flanker.frameNStart = frameN  # exact frame index
                    prac_score_value3_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_score_value3_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_value3_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_value3_Flanker.status = STARTED
                    prac_score_value3_Flanker.setAutoDraw(True)
                
                # if prac_score_value3_Flanker is active this frame...
                if prac_score_value3_Flanker.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_value3_Flanker is stopping this frame...
                if prac_score_value3_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_value3_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_value3_Flanker.tStop = t  # not accounting for scr refresh
                        prac_score_value3_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_value3_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_value3_Flanker.status = FINISHED
                        prac_score_value3_Flanker.setAutoDraw(False)
                
                # *prac_time_remaining3_Flanker* updates
                
                # if prac_time_remaining3_Flanker is starting this frame...
                if prac_time_remaining3_Flanker.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_time_remaining3_Flanker.frameNStart = frameN  # exact frame index
                    prac_time_remaining3_Flanker.tStart = t  # local t and not account for scr refresh
                    prac_time_remaining3_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_time_remaining3_Flanker, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_time_remaining3_Flanker.status = STARTED
                    prac_time_remaining3_Flanker.setAutoDraw(True)
                
                # if prac_time_remaining3_Flanker is active this frame...
                if prac_time_remaining3_Flanker.status == STARTED:
                    # update params
                    prac_time_remaining3_Flanker.setProgress(timeRemaining, log=False)
                
                # if prac_time_remaining3_Flanker is stopping this frame...
                if prac_time_remaining3_Flanker.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_time_remaining3_Flanker.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_time_remaining3_Flanker.tStop = t  # not accounting for scr refresh
                        prac_time_remaining3_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_time_remaining3_Flanker.frameNStop = frameN  # exact frame index
                        # update status
                        prac_time_remaining3_Flanker.status = FINISHED
                        prac_time_remaining3_Flanker.setAutoDraw(False)
                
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
                        currentRoutine=prac_feedback_Flanker,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    prac_feedback_Flanker.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if prac_feedback_Flanker.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in prac_feedback_Flanker.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "prac_feedback_Flanker" ---
            for thisComponent in prac_feedback_Flanker.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for prac_feedback_Flanker
            prac_feedback_Flanker.tStop = globalClock.getTime(format='float')
            prac_feedback_Flanker.tStopRefresh = tThisFlipGlobal
            # Run 'End Routine' code from prac_feedback_data_Flanker
            #save data
            if trialClock.getTime() <= prac_time and time_out == 0:
                thisExp.addData("Score",score)
                thisExp.addData("ACC",ACC)
                thisExp.addData("PRACRIT","Prac")
                thisExp.addData("Task","Flanker")
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if prac_feedback_Flanker.maxDurationReached:
                routineTimer.addTime(-prac_feedback_Flanker.maxDuration)
            elif prac_feedback_Flanker.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-1.000000)
            # mark thisPractice_loop_Flanker as finished
            if hasattr(thisPractice_loop_Flanker, 'status'):
                thisPractice_loop_Flanker.status = FINISHED
            # if awaiting a pause, pause now
            if practice_loop_Flanker.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                practice_loop_Flanker.status = STARTED
            thisExp.nextEntry()
            
        # completed 999.0 repeats of 'practice_loop_Flanker'
        practice_loop_Flanker.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        # --- Prepare to start Routine "pass_or_fail_Flanker" ---
        # create an object to store info about Routine pass_or_fail_Flanker
        pass_or_fail_Flanker = data.Routine(
            name='pass_or_fail_Flanker',
            components=[],
        )
        pass_or_fail_Flanker.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from skipCode4_Flanker
        if skipFlanker == True:
            continueRoutine = False
        # Run 'Begin Routine' code from pass_fail_Flanker
        if score >= prac_MinScore:
            pass_prac = 1
            prac_repeat_Flanker.finished = True
        else:
            pass_prac = 0
        # store start times for pass_or_fail_Flanker
        pass_or_fail_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        pass_or_fail_Flanker.tStart = globalClock.getTime(format='float')
        pass_or_fail_Flanker.status = STARTED
        pass_or_fail_Flanker.maxDuration = None
        # keep track of which components have finished
        pass_or_fail_FlankerComponents = pass_or_fail_Flanker.components
        for thisComponent in pass_or_fail_Flanker.components:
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
        
        # --- Run Routine "pass_or_fail_Flanker" ---
        thisExp.currentRoutine = pass_or_fail_Flanker
        pass_or_fail_Flanker.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisPrac_repeat_Flanker, 'status') and thisPrac_repeat_Flanker.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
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
                    currentRoutine=pass_or_fail_Flanker,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                pass_or_fail_Flanker.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if pass_or_fail_Flanker.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in pass_or_fail_Flanker.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "pass_or_fail_Flanker" ---
        for thisComponent in pass_or_fail_Flanker.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for pass_or_fail_Flanker
        pass_or_fail_Flanker.tStop = globalClock.getTime(format='float')
        pass_or_fail_Flanker.tStopRefresh = tThisFlipGlobal
        # the Routine "pass_or_fail_Flanker" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "prac_failed_Flanker" ---
        # create an object to store info about Routine prac_failed_Flanker
        prac_failed_Flanker = data.Routine(
            name='prac_failed_Flanker',
            components=[prac_failed_instructions1_Flanker, prac_failed_instructions2_Flanker, prac_failed_instructions3_Flanker, prac_failed_instructions4_Flanker, prac_failed_instructions5_Flanker, prac_failed_instructions6_Flanker, prac_failed_stim1_Flanker, prac_failed_resp1_Flanker, prac_failed_resp2_Flanker, prac_failed_feedback1_Flanker, prac_failed_feedback2_Flanker, prac_failed_key_Flanker],
        )
        prac_failed_Flanker.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from skipCode5_Flanker
        if skipFlanker == True:
            continueRoutine = False
        # Run 'Begin Routine' code from reset_prac_loop_Flanker
        score = 0
        Trial = 0
        # create starting attributes for prac_failed_key_Flanker
        prac_failed_key_Flanker.keys = []
        prac_failed_key_Flanker.rt = []
        _prac_failed_key_Flanker_allKeys = []
        # store start times for prac_failed_Flanker
        prac_failed_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        prac_failed_Flanker.tStart = globalClock.getTime(format='float')
        prac_failed_Flanker.status = STARTED
        prac_failed_Flanker.maxDuration = None
        # skip Routine prac_failed_Flanker if its 'Skip if' condition is True
        prac_failed_Flanker.skipped = continueRoutine and not (pass_prac == 1)
        continueRoutine = prac_failed_Flanker.skipped
        # keep track of which components have finished
        prac_failed_FlankerComponents = prac_failed_Flanker.components
        for thisComponent in prac_failed_Flanker.components:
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
        
        # --- Run Routine "prac_failed_Flanker" ---
        thisExp.currentRoutine = prac_failed_Flanker
        prac_failed_Flanker.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisPrac_repeat_Flanker, 'status') and thisPrac_repeat_Flanker.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *prac_failed_instructions1_Flanker* updates
            
            # if prac_failed_instructions1_Flanker is starting this frame...
            if prac_failed_instructions1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions1_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_instructions1_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions1_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions1_Flanker.status = STARTED
                prac_failed_instructions1_Flanker.setAutoDraw(True)
            
            # if prac_failed_instructions1_Flanker is active this frame...
            if prac_failed_instructions1_Flanker.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions2_Flanker* updates
            
            # if prac_failed_instructions2_Flanker is starting this frame...
            if prac_failed_instructions2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions2_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_instructions2_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions2_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions2_Flanker.status = STARTED
                prac_failed_instructions2_Flanker.setAutoDraw(True)
            
            # if prac_failed_instructions2_Flanker is active this frame...
            if prac_failed_instructions2_Flanker.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions3_Flanker* updates
            
            # if prac_failed_instructions3_Flanker is starting this frame...
            if prac_failed_instructions3_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions3_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_instructions3_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions3_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions3_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions3_Flanker.status = STARTED
                prac_failed_instructions3_Flanker.setAutoDraw(True)
            
            # if prac_failed_instructions3_Flanker is active this frame...
            if prac_failed_instructions3_Flanker.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions4_Flanker* updates
            
            # if prac_failed_instructions4_Flanker is starting this frame...
            if prac_failed_instructions4_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions4_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_instructions4_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions4_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions4_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions4_Flanker.status = STARTED
                prac_failed_instructions4_Flanker.setAutoDraw(True)
            
            # if prac_failed_instructions4_Flanker is active this frame...
            if prac_failed_instructions4_Flanker.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions5_Flanker* updates
            
            # if prac_failed_instructions5_Flanker is starting this frame...
            if prac_failed_instructions5_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions5_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_instructions5_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions5_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions5_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions5_Flanker.status = STARTED
                prac_failed_instructions5_Flanker.setAutoDraw(True)
            
            # if prac_failed_instructions5_Flanker is active this frame...
            if prac_failed_instructions5_Flanker.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions6_Flanker* updates
            
            # if prac_failed_instructions6_Flanker is starting this frame...
            if prac_failed_instructions6_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions6_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_instructions6_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions6_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions6_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions6_Flanker.status = STARTED
                prac_failed_instructions6_Flanker.setAutoDraw(True)
            
            # if prac_failed_instructions6_Flanker is active this frame...
            if prac_failed_instructions6_Flanker.status == STARTED:
                # update params
                pass
            
            # *prac_failed_stim1_Flanker* updates
            
            # if prac_failed_stim1_Flanker is starting this frame...
            if prac_failed_stim1_Flanker.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_stim1_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_stim1_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_stim1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_stim1_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_stim1_Flanker.status = STARTED
                prac_failed_stim1_Flanker.setAutoDraw(True)
            
            # if prac_failed_stim1_Flanker is active this frame...
            if prac_failed_stim1_Flanker.status == STARTED:
                # update params
                pass
            
            # *prac_failed_resp1_Flanker* updates
            
            # if prac_failed_resp1_Flanker is starting this frame...
            if prac_failed_resp1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_resp1_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_resp1_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_resp1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_resp1_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_resp1_Flanker.status = STARTED
                prac_failed_resp1_Flanker.setAutoDraw(True)
            
            # if prac_failed_resp1_Flanker is active this frame...
            if prac_failed_resp1_Flanker.status == STARTED:
                # update params
                pass
            
            # *prac_failed_resp2_Flanker* updates
            
            # if prac_failed_resp2_Flanker is starting this frame...
            if prac_failed_resp2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_resp2_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_resp2_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_resp2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_resp2_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_resp2_Flanker.status = STARTED
                prac_failed_resp2_Flanker.setAutoDraw(True)
            
            # if prac_failed_resp2_Flanker is active this frame...
            if prac_failed_resp2_Flanker.status == STARTED:
                # update params
                pass
            
            # *prac_failed_feedback1_Flanker* updates
            
            # if prac_failed_feedback1_Flanker is starting this frame...
            if prac_failed_feedback1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_feedback1_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_feedback1_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_feedback1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_feedback1_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_feedback1_Flanker.status = STARTED
                prac_failed_feedback1_Flanker.setAutoDraw(True)
            
            # if prac_failed_feedback1_Flanker is active this frame...
            if prac_failed_feedback1_Flanker.status == STARTED:
                # update params
                pass
            
            # *prac_failed_feedback2_Flanker* updates
            
            # if prac_failed_feedback2_Flanker is starting this frame...
            if prac_failed_feedback2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_feedback2_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_feedback2_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_feedback2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_feedback2_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_feedback2_Flanker.status = STARTED
                prac_failed_feedback2_Flanker.setAutoDraw(True)
            
            # if prac_failed_feedback2_Flanker is active this frame...
            if prac_failed_feedback2_Flanker.status == STARTED:
                # update params
                pass
            
            # *prac_failed_key_Flanker* updates
            
            # if prac_failed_key_Flanker is starting this frame...
            if prac_failed_key_Flanker.status == NOT_STARTED and t >= 3-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_key_Flanker.frameNStart = frameN  # exact frame index
                prac_failed_key_Flanker.tStart = t  # local t and not account for scr refresh
                prac_failed_key_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_key_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_key_Flanker.status = STARTED
                # keyboard checking is just starting
                prac_failed_key_Flanker.clock.reset()  # now t=0
            if prac_failed_key_Flanker.status == STARTED:
                theseKeys = prac_failed_key_Flanker.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _prac_failed_key_Flanker_allKeys.extend(theseKeys)
                if len(_prac_failed_key_Flanker_allKeys):
                    prac_failed_key_Flanker.keys = _prac_failed_key_Flanker_allKeys[-1].name  # just the last key pressed
                    prac_failed_key_Flanker.rt = _prac_failed_key_Flanker_allKeys[-1].rt
                    prac_failed_key_Flanker.duration = _prac_failed_key_Flanker_allKeys[-1].duration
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
                    currentRoutine=prac_failed_Flanker,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                prac_failed_Flanker.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if prac_failed_Flanker.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in prac_failed_Flanker.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "prac_failed_Flanker" ---
        for thisComponent in prac_failed_Flanker.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for prac_failed_Flanker
        prac_failed_Flanker.tStop = globalClock.getTime(format='float')
        prac_failed_Flanker.tStopRefresh = tThisFlipGlobal
        # the Routine "prac_failed_Flanker" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisPrac_repeat_Flanker as finished
        if hasattr(thisPrac_repeat_Flanker, 'status'):
            thisPrac_repeat_Flanker.status = FINISHED
        # if awaiting a pause, pause now
        if prac_repeat_Flanker.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            prac_repeat_Flanker.status = STARTED
        thisExp.nextEntry()
        
    # completed 999.0 repeats of 'prac_repeat_Flanker'
    prac_repeat_Flanker.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "prac_passed_Flanker" ---
    # create an object to store info about Routine prac_passed_Flanker
    prac_passed_Flanker = data.Routine(
        name='prac_passed_Flanker',
        components=[crit_instructions1_Flanker, crit_instructions2_Flanker, crit_instructions3_Flanker, crit_instructions4_Flanker, crit_instructions5_Flanker, crit_instructions6_Flanker, crit_example_stim1_Flanker, crit_example_resp1_Flanker, crit_example_resp2_Flanker, crit_example_feedback1_Flanker, crit_example_feedback2_Flanker, begin_crit_Flanker],
    )
    prac_passed_Flanker.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from skipCode6_Flanker
    if skipFlanker == True:
        continueRoutine = False
    # Run 'Begin Routine' code from reset_score_Flanker
    score = 0
    Trial = 0
    # create starting attributes for begin_crit_Flanker
    begin_crit_Flanker.keys = []
    begin_crit_Flanker.rt = []
    _begin_crit_Flanker_allKeys = []
    # store start times for prac_passed_Flanker
    prac_passed_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    prac_passed_Flanker.tStart = globalClock.getTime(format='float')
    prac_passed_Flanker.status = STARTED
    prac_passed_Flanker.maxDuration = None
    # keep track of which components have finished
    prac_passed_FlankerComponents = prac_passed_Flanker.components
    for thisComponent in prac_passed_Flanker.components:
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
    
    # --- Run Routine "prac_passed_Flanker" ---
    thisExp.currentRoutine = prac_passed_Flanker
    prac_passed_Flanker.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *crit_instructions1_Flanker* updates
        
        # if crit_instructions1_Flanker is starting this frame...
        if crit_instructions1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions1_Flanker.frameNStart = frameN  # exact frame index
            crit_instructions1_Flanker.tStart = t  # local t and not account for scr refresh
            crit_instructions1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions1_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions1_Flanker.status = STARTED
            crit_instructions1_Flanker.setAutoDraw(True)
        
        # if crit_instructions1_Flanker is active this frame...
        if crit_instructions1_Flanker.status == STARTED:
            # update params
            pass
        
        # *crit_instructions2_Flanker* updates
        
        # if crit_instructions2_Flanker is starting this frame...
        if crit_instructions2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions2_Flanker.frameNStart = frameN  # exact frame index
            crit_instructions2_Flanker.tStart = t  # local t and not account for scr refresh
            crit_instructions2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions2_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions2_Flanker.status = STARTED
            crit_instructions2_Flanker.setAutoDraw(True)
        
        # if crit_instructions2_Flanker is active this frame...
        if crit_instructions2_Flanker.status == STARTED:
            # update params
            pass
        
        # *crit_instructions3_Flanker* updates
        
        # if crit_instructions3_Flanker is starting this frame...
        if crit_instructions3_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions3_Flanker.frameNStart = frameN  # exact frame index
            crit_instructions3_Flanker.tStart = t  # local t and not account for scr refresh
            crit_instructions3_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions3_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions3_Flanker.status = STARTED
            crit_instructions3_Flanker.setAutoDraw(True)
        
        # if crit_instructions3_Flanker is active this frame...
        if crit_instructions3_Flanker.status == STARTED:
            # update params
            pass
        
        # *crit_instructions4_Flanker* updates
        
        # if crit_instructions4_Flanker is starting this frame...
        if crit_instructions4_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions4_Flanker.frameNStart = frameN  # exact frame index
            crit_instructions4_Flanker.tStart = t  # local t and not account for scr refresh
            crit_instructions4_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions4_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions4_Flanker.status = STARTED
            crit_instructions4_Flanker.setAutoDraw(True)
        
        # if crit_instructions4_Flanker is active this frame...
        if crit_instructions4_Flanker.status == STARTED:
            # update params
            pass
        
        # *crit_instructions5_Flanker* updates
        
        # if crit_instructions5_Flanker is starting this frame...
        if crit_instructions5_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions5_Flanker.frameNStart = frameN  # exact frame index
            crit_instructions5_Flanker.tStart = t  # local t and not account for scr refresh
            crit_instructions5_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions5_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions5_Flanker.status = STARTED
            crit_instructions5_Flanker.setAutoDraw(True)
        
        # if crit_instructions5_Flanker is active this frame...
        if crit_instructions5_Flanker.status == STARTED:
            # update params
            pass
        
        # *crit_instructions6_Flanker* updates
        
        # if crit_instructions6_Flanker is starting this frame...
        if crit_instructions6_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions6_Flanker.frameNStart = frameN  # exact frame index
            crit_instructions6_Flanker.tStart = t  # local t and not account for scr refresh
            crit_instructions6_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions6_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions6_Flanker.status = STARTED
            crit_instructions6_Flanker.setAutoDraw(True)
        
        # if crit_instructions6_Flanker is active this frame...
        if crit_instructions6_Flanker.status == STARTED:
            # update params
            pass
        
        # *crit_example_stim1_Flanker* updates
        
        # if crit_example_stim1_Flanker is starting this frame...
        if crit_example_stim1_Flanker.status == NOT_STARTED and t >= 0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_stim1_Flanker.frameNStart = frameN  # exact frame index
            crit_example_stim1_Flanker.tStart = t  # local t and not account for scr refresh
            crit_example_stim1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_stim1_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_stim1_Flanker.status = STARTED
            crit_example_stim1_Flanker.setAutoDraw(True)
        
        # if crit_example_stim1_Flanker is active this frame...
        if crit_example_stim1_Flanker.status == STARTED:
            # update params
            pass
        
        # *crit_example_resp1_Flanker* updates
        
        # if crit_example_resp1_Flanker is starting this frame...
        if crit_example_resp1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_resp1_Flanker.frameNStart = frameN  # exact frame index
            crit_example_resp1_Flanker.tStart = t  # local t and not account for scr refresh
            crit_example_resp1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_resp1_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_resp1_Flanker.status = STARTED
            crit_example_resp1_Flanker.setAutoDraw(True)
        
        # if crit_example_resp1_Flanker is active this frame...
        if crit_example_resp1_Flanker.status == STARTED:
            # update params
            pass
        
        # *crit_example_resp2_Flanker* updates
        
        # if crit_example_resp2_Flanker is starting this frame...
        if crit_example_resp2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_resp2_Flanker.frameNStart = frameN  # exact frame index
            crit_example_resp2_Flanker.tStart = t  # local t and not account for scr refresh
            crit_example_resp2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_resp2_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_resp2_Flanker.status = STARTED
            crit_example_resp2_Flanker.setAutoDraw(True)
        
        # if crit_example_resp2_Flanker is active this frame...
        if crit_example_resp2_Flanker.status == STARTED:
            # update params
            pass
        
        # *crit_example_feedback1_Flanker* updates
        
        # if crit_example_feedback1_Flanker is starting this frame...
        if crit_example_feedback1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_feedback1_Flanker.frameNStart = frameN  # exact frame index
            crit_example_feedback1_Flanker.tStart = t  # local t and not account for scr refresh
            crit_example_feedback1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_feedback1_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_feedback1_Flanker.status = STARTED
            crit_example_feedback1_Flanker.setAutoDraw(True)
        
        # if crit_example_feedback1_Flanker is active this frame...
        if crit_example_feedback1_Flanker.status == STARTED:
            # update params
            pass
        
        # *crit_example_feedback2_Flanker* updates
        
        # if crit_example_feedback2_Flanker is starting this frame...
        if crit_example_feedback2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_feedback2_Flanker.frameNStart = frameN  # exact frame index
            crit_example_feedback2_Flanker.tStart = t  # local t and not account for scr refresh
            crit_example_feedback2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_feedback2_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_feedback2_Flanker.status = STARTED
            crit_example_feedback2_Flanker.setAutoDraw(True)
        
        # if crit_example_feedback2_Flanker is active this frame...
        if crit_example_feedback2_Flanker.status == STARTED:
            # update params
            pass
        
        # *begin_crit_Flanker* updates
        
        # if begin_crit_Flanker is starting this frame...
        if begin_crit_Flanker.status == NOT_STARTED and t >= 3-frameTolerance:
            # keep track of start time/frame for later
            begin_crit_Flanker.frameNStart = frameN  # exact frame index
            begin_crit_Flanker.tStart = t  # local t and not account for scr refresh
            begin_crit_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(begin_crit_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            begin_crit_Flanker.status = STARTED
            # keyboard checking is just starting
            begin_crit_Flanker.clock.reset()  # now t=0
        if begin_crit_Flanker.status == STARTED:
            theseKeys = begin_crit_Flanker.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _begin_crit_Flanker_allKeys.extend(theseKeys)
            if len(_begin_crit_Flanker_allKeys):
                begin_crit_Flanker.keys = _begin_crit_Flanker_allKeys[-1].name  # just the last key pressed
                begin_crit_Flanker.rt = _begin_crit_Flanker_allKeys[-1].rt
                begin_crit_Flanker.duration = _begin_crit_Flanker_allKeys[-1].duration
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
                currentRoutine=prac_passed_Flanker,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            prac_passed_Flanker.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if prac_passed_Flanker.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in prac_passed_Flanker.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "prac_passed_Flanker" ---
    for thisComponent in prac_passed_Flanker.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for prac_passed_Flanker
    prac_passed_Flanker.tStop = globalClock.getTime(format='float')
    prac_passed_Flanker.tStopRefresh = tThisFlipGlobal
    # check responses
    if begin_crit_Flanker.keys in ['', [], None]:  # No response was made
        begin_crit_Flanker.keys = None
    thisExp.addData('begin_crit_Flanker.keys',begin_crit_Flanker.keys)
    if begin_crit_Flanker.keys != None:  # we had a response
        thisExp.addData('begin_crit_Flanker.rt', begin_crit_Flanker.rt)
        thisExp.addData('begin_crit_Flanker.duration', begin_crit_Flanker.duration)
    thisExp.nextEntry()
    # the Routine "prac_passed_Flanker" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "crit_countdown_Flanker" ---
    # create an object to store info about Routine crit_countdown_Flanker
    crit_countdown_Flanker = data.Routine(
        name='crit_countdown_Flanker',
        components=[critCount3_Flanker, critCount2_Flanker, critCount1_Flanker, critCount_heading_Flanker],
    )
    crit_countdown_Flanker.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from skipCode7_Flanker
    if skipFlanker == True:
        continueRoutine = False
    # store start times for crit_countdown_Flanker
    crit_countdown_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    crit_countdown_Flanker.tStart = globalClock.getTime(format='float')
    crit_countdown_Flanker.status = STARTED
    crit_countdown_Flanker.maxDuration = None
    # keep track of which components have finished
    crit_countdown_FlankerComponents = crit_countdown_Flanker.components
    for thisComponent in crit_countdown_Flanker.components:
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
    
    # --- Run Routine "crit_countdown_Flanker" ---
    thisExp.currentRoutine = crit_countdown_Flanker
    crit_countdown_Flanker.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 3.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *critCount3_Flanker* updates
        
        # if critCount3_Flanker is starting this frame...
        if critCount3_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            critCount3_Flanker.frameNStart = frameN  # exact frame index
            critCount3_Flanker.tStart = t  # local t and not account for scr refresh
            critCount3_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount3_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount3_Flanker.status = STARTED
            critCount3_Flanker.setAutoDraw(True)
        
        # if critCount3_Flanker is active this frame...
        if critCount3_Flanker.status == STARTED:
            # update params
            pass
        
        # if critCount3_Flanker is stopping this frame...
        if critCount3_Flanker.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount3_Flanker.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                critCount3_Flanker.tStop = t  # not accounting for scr refresh
                critCount3_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                critCount3_Flanker.frameNStop = frameN  # exact frame index
                # update status
                critCount3_Flanker.status = FINISHED
                critCount3_Flanker.setAutoDraw(False)
        
        # *critCount2_Flanker* updates
        
        # if critCount2_Flanker is starting this frame...
        if critCount2_Flanker.status == NOT_STARTED and t >= 1.0-frameTolerance:
            # keep track of start time/frame for later
            critCount2_Flanker.frameNStart = frameN  # exact frame index
            critCount2_Flanker.tStart = t  # local t and not account for scr refresh
            critCount2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount2_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount2_Flanker.status = STARTED
            critCount2_Flanker.setAutoDraw(True)
        
        # if critCount2_Flanker is active this frame...
        if critCount2_Flanker.status == STARTED:
            # update params
            pass
        
        # if critCount2_Flanker is stopping this frame...
        if critCount2_Flanker.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount2_Flanker.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                critCount2_Flanker.tStop = t  # not accounting for scr refresh
                critCount2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                critCount2_Flanker.frameNStop = frameN  # exact frame index
                # update status
                critCount2_Flanker.status = FINISHED
                critCount2_Flanker.setAutoDraw(False)
        
        # *critCount1_Flanker* updates
        
        # if critCount1_Flanker is starting this frame...
        if critCount1_Flanker.status == NOT_STARTED and t >= 2-frameTolerance:
            # keep track of start time/frame for later
            critCount1_Flanker.frameNStart = frameN  # exact frame index
            critCount1_Flanker.tStart = t  # local t and not account for scr refresh
            critCount1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount1_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount1_Flanker.status = STARTED
            critCount1_Flanker.setAutoDraw(True)
        
        # if critCount1_Flanker is active this frame...
        if critCount1_Flanker.status == STARTED:
            # update params
            pass
        
        # if critCount1_Flanker is stopping this frame...
        if critCount1_Flanker.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount1_Flanker.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                critCount1_Flanker.tStop = t  # not accounting for scr refresh
                critCount1_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                critCount1_Flanker.frameNStop = frameN  # exact frame index
                # update status
                critCount1_Flanker.status = FINISHED
                critCount1_Flanker.setAutoDraw(False)
        
        # *critCount_heading_Flanker* updates
        
        # if critCount_heading_Flanker is starting this frame...
        if critCount_heading_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            critCount_heading_Flanker.frameNStart = frameN  # exact frame index
            critCount_heading_Flanker.tStart = t  # local t and not account for scr refresh
            critCount_heading_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount_heading_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount_heading_Flanker.status = STARTED
            critCount_heading_Flanker.setAutoDraw(True)
        
        # if critCount_heading_Flanker is active this frame...
        if critCount_heading_Flanker.status == STARTED:
            # update params
            pass
        
        # if critCount_heading_Flanker is stopping this frame...
        if critCount_heading_Flanker.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount_heading_Flanker.tStartRefresh + 3-frameTolerance:
                # keep track of stop time/frame for later
                critCount_heading_Flanker.tStop = t  # not accounting for scr refresh
                critCount_heading_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                critCount_heading_Flanker.frameNStop = frameN  # exact frame index
                # update status
                critCount_heading_Flanker.status = FINISHED
                critCount_heading_Flanker.setAutoDraw(False)
        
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
                currentRoutine=crit_countdown_Flanker,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            crit_countdown_Flanker.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if crit_countdown_Flanker.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in crit_countdown_Flanker.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "crit_countdown_Flanker" ---
    for thisComponent in crit_countdown_Flanker.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for crit_countdown_Flanker
    crit_countdown_Flanker.tStop = globalClock.getTime(format='float')
    crit_countdown_Flanker.tStopRefresh = tThisFlipGlobal
    # Run 'End Routine' code from trialClock_Flanker2
    trialClock.reset()
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if crit_countdown_Flanker.maxDurationReached:
        routineTimer.addTime(-crit_countdown_Flanker.maxDuration)
    elif crit_countdown_Flanker.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-3.000000)
    thisExp.nextEntry()
    
    # set up handler to look after randomisation of conditions etc
    critical_loop_Flanker = data.TrialHandler2(
        name='critical_loop_Flanker',
        nReps=999.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('stim/stim_sheet_Flanker.xlsx'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(critical_loop_Flanker)  # add the loop to the experiment
    thisCritical_loop_Flanker = critical_loop_Flanker.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisCritical_loop_Flanker.rgb)
    if thisCritical_loop_Flanker != None:
        for paramName in thisCritical_loop_Flanker:
            globals()[paramName] = thisCritical_loop_Flanker[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisCritical_loop_Flanker in critical_loop_Flanker:
        critical_loop_Flanker.status = STARTED
        if hasattr(thisCritical_loop_Flanker, 'status'):
            thisCritical_loop_Flanker.status = STARTED
        currentLoop = critical_loop_Flanker
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisCritical_loop_Flanker.rgb)
        if thisCritical_loop_Flanker != None:
            for paramName in thisCritical_loop_Flanker:
                globals()[paramName] = thisCritical_loop_Flanker[paramName]
        
        # --- Prepare to start Routine "crit_trials_Flanker" ---
        # create an object to store info about Routine crit_trials_Flanker
        crit_trials_Flanker = data.Routine(
            name='crit_trials_Flanker',
            components=[crit_stim_image_Flanker, crit_resp1_image_Flanker, crit_resp2_image_Flanker, crit_resp_Flanker, crit_score_heading_Flanker, crit_score_value_Flanker, crit_time_remaining1_Flanker],
        )
        crit_trials_Flanker.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from skipCode8_Flanker
        if skipFlanker == True:
            critical_loop_Flanker.finished = True
            continueRoutine = False
        crit_stim_image_Flanker.setImage(stim)
        crit_resp1_image_Flanker.setImage(resp1)
        crit_resp2_image_Flanker.setImage(resp2)
        # create starting attributes for crit_resp_Flanker
        crit_resp_Flanker.keys = []
        crit_resp_Flanker.rt = []
        _crit_resp_Flanker_allKeys = []
        crit_score_value_Flanker.setText(score)
        # store start times for crit_trials_Flanker
        crit_trials_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        crit_trials_Flanker.tStart = globalClock.getTime(format='float')
        crit_trials_Flanker.status = STARTED
        crit_trials_Flanker.maxDuration = None
        # keep track of which components have finished
        crit_trials_FlankerComponents = crit_trials_Flanker.components
        for thisComponent in crit_trials_Flanker.components:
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
        
        # --- Run Routine "crit_trials_Flanker" ---
        thisExp.currentRoutine = crit_trials_Flanker
        crit_trials_Flanker.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisCritical_loop_Flanker, 'status') and thisCritical_loop_Flanker.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from crit_timer_Flanker
            if trialClock.getTime() > crit_time:
                continueRoutine = False  # stops current routine
                critical_loop_Flanker.finished = True   # ends the loop
            
            # Time progress bar
            timeRemaining = 1 - (trialClock.getTime() / crit_time)
            if timeRemaining < 0:
                timeRemaining = 0
            
            # *crit_stim_image_Flanker* updates
            
            # if crit_stim_image_Flanker is starting this frame...
            if crit_stim_image_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_stim_image_Flanker.frameNStart = frameN  # exact frame index
                crit_stim_image_Flanker.tStart = t  # local t and not account for scr refresh
                crit_stim_image_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_stim_image_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_stim_image_Flanker.status = STARTED
                crit_stim_image_Flanker.setAutoDraw(True)
            
            # if crit_stim_image_Flanker is active this frame...
            if crit_stim_image_Flanker.status == STARTED:
                # update params
                pass
            
            # *crit_resp1_image_Flanker* updates
            
            # if crit_resp1_image_Flanker is starting this frame...
            if crit_resp1_image_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp1_image_Flanker.frameNStart = frameN  # exact frame index
                crit_resp1_image_Flanker.tStart = t  # local t and not account for scr refresh
                crit_resp1_image_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp1_image_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp1_image_Flanker.status = STARTED
                crit_resp1_image_Flanker.setAutoDraw(True)
            
            # if crit_resp1_image_Flanker is active this frame...
            if crit_resp1_image_Flanker.status == STARTED:
                # update params
                pass
            
            # *crit_resp2_image_Flanker* updates
            
            # if crit_resp2_image_Flanker is starting this frame...
            if crit_resp2_image_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp2_image_Flanker.frameNStart = frameN  # exact frame index
                crit_resp2_image_Flanker.tStart = t  # local t and not account for scr refresh
                crit_resp2_image_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp2_image_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp2_image_Flanker.status = STARTED
                crit_resp2_image_Flanker.setAutoDraw(True)
            
            # if crit_resp2_image_Flanker is active this frame...
            if crit_resp2_image_Flanker.status == STARTED:
                # update params
                pass
            
            # *crit_resp_Flanker* updates
            
            # if crit_resp_Flanker is starting this frame...
            if crit_resp_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp_Flanker.frameNStart = frameN  # exact frame index
                crit_resp_Flanker.tStart = t  # local t and not account for scr refresh
                crit_resp_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp_Flanker.status = STARTED
                # keyboard checking is just starting
                crit_resp_Flanker.clock.reset()  # now t=0
            if crit_resp_Flanker.status == STARTED:
                theseKeys = crit_resp_Flanker.getKeys(keyList=['q','p'], ignoreKeys=["escape"], waitRelease=False)
                _crit_resp_Flanker_allKeys.extend(theseKeys)
                if len(_crit_resp_Flanker_allKeys):
                    crit_resp_Flanker.keys = _crit_resp_Flanker_allKeys[-1].name  # just the last key pressed
                    crit_resp_Flanker.rt = _crit_resp_Flanker_allKeys[-1].rt
                    crit_resp_Flanker.duration = _crit_resp_Flanker_allKeys[-1].duration
                    # a response ends the routine
                    continueRoutine = False
            
            # *crit_score_heading_Flanker* updates
            
            # if crit_score_heading_Flanker is starting this frame...
            if crit_score_heading_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_heading_Flanker.frameNStart = frameN  # exact frame index
                crit_score_heading_Flanker.tStart = t  # local t and not account for scr refresh
                crit_score_heading_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_heading_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_heading_Flanker.status = STARTED
                crit_score_heading_Flanker.setAutoDraw(True)
            
            # if crit_score_heading_Flanker is active this frame...
            if crit_score_heading_Flanker.status == STARTED:
                # update params
                pass
            
            # *crit_score_value_Flanker* updates
            
            # if crit_score_value_Flanker is starting this frame...
            if crit_score_value_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_value_Flanker.frameNStart = frameN  # exact frame index
                crit_score_value_Flanker.tStart = t  # local t and not account for scr refresh
                crit_score_value_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_value_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_value_Flanker.status = STARTED
                crit_score_value_Flanker.setAutoDraw(True)
            
            # if crit_score_value_Flanker is active this frame...
            if crit_score_value_Flanker.status == STARTED:
                # update params
                pass
            
            # *crit_time_remaining1_Flanker* updates
            
            # if crit_time_remaining1_Flanker is starting this frame...
            if crit_time_remaining1_Flanker.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                crit_time_remaining1_Flanker.frameNStart = frameN  # exact frame index
                crit_time_remaining1_Flanker.tStart = t  # local t and not account for scr refresh
                crit_time_remaining1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_time_remaining1_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_time_remaining1_Flanker.status = STARTED
                crit_time_remaining1_Flanker.setAutoDraw(True)
            
            # if crit_time_remaining1_Flanker is active this frame...
            if crit_time_remaining1_Flanker.status == STARTED:
                # update params
                crit_time_remaining1_Flanker.setProgress(timeRemaining, log=False)
            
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
                    currentRoutine=crit_trials_Flanker,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                crit_trials_Flanker.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if crit_trials_Flanker.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in crit_trials_Flanker.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "crit_trials_Flanker" ---
        for thisComponent in crit_trials_Flanker.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for crit_trials_Flanker
        crit_trials_Flanker.tStop = globalClock.getTime(format='float')
        crit_trials_Flanker.tStopRefresh = tThisFlipGlobal
        # the Routine "crit_trials_Flanker" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "crit_feedback_Flanker" ---
        # create an object to store info about Routine crit_feedback_Flanker
        crit_feedback_Flanker = data.Routine(
            name='crit_feedback_Flanker',
            components=[crit_stim_feedback_Flanker, crit_resp1_feedback_Flanker, crit_resp2_feedback_Flanker, crit_feedback_text1_Flanker, crit_feedback_text2_Flanker, crit_feedback1_Flanker, crit_feedback2_Flanker, crit_score_heading2_Flanker, crit_score_value2_Flanker, crit_time_remaining2_Flanker],
        )
        crit_feedback_Flanker.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        crit_stim_feedback_Flanker.setImage(stim)
        crit_resp1_feedback_Flanker.setImage(resp1)
        crit_resp2_feedback_Flanker.setImage(resp2)
        # Run 'Begin Routine' code from crit_feedback_data_Flanker
        # Determine feedback
        RESP = crit_resp_Flanker.keys
        RT = crit_resp_Flanker.rt
        Trial += 1
        
        if trialClock.getTime() <= crit_time:
            if RESP == CRESP: # Set correct values
                ACC = 1
                feedback_txt = "Correct!"
                score += 1
                score_feedback = "Score +1"
                correct_sound.setVolume(1)
                correct_sound.play()
            else: # Set incorrect values
                ACC = 0
                feedback_txt = "Incorrect!"
                score -= 1
                score_feedback = "Score -1"
                incorrect_sound.setVolume(1)
                incorrect_sound.play()
        
        # Save data
        if trialClock.getTime() <= crit_time:
            thisExp.addData("Trial",Trial)
            thisExp.addData("RESP",RESP)
            thisExp.addData("RT",RT)
            thisExp.addData("Score",score)
            thisExp.addData("ACC",ACC)
            thisExp.addData("PRACRIT","Crit")
            thisExp.addData("Task","Flanker")
        crit_feedback_text1_Flanker.setText(feedback_txt)
        crit_feedback_text2_Flanker.setText(score_feedback)
        crit_feedback1_Flanker.setImage(feedback1)
        crit_feedback2_Flanker.setImage(feedback2)
        crit_score_value2_Flanker.setText(score)
        # store start times for crit_feedback_Flanker
        crit_feedback_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        crit_feedback_Flanker.tStart = globalClock.getTime(format='float')
        crit_feedback_Flanker.status = STARTED
        crit_feedback_Flanker.maxDuration = None
        # keep track of which components have finished
        crit_feedback_FlankerComponents = crit_feedback_Flanker.components
        for thisComponent in crit_feedback_Flanker.components:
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
        
        # --- Run Routine "crit_feedback_Flanker" ---
        thisExp.currentRoutine = crit_feedback_Flanker
        crit_feedback_Flanker.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisCritical_loop_Flanker, 'status') and thisCritical_loop_Flanker.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from crit_timer2_Flanker
            if trialClock.getTime() > crit_time:
                continueRoutine = False  # stops current routine
                critical_loop_Flanker.finished = True   # ends the loop
            
            # Time progress bar
            timeRemaining = 1 - (trialClock.getTime() / crit_time)
            if timeRemaining < 0:
                timeRemaining = 0
            
            # *crit_stim_feedback_Flanker* updates
            
            # if crit_stim_feedback_Flanker is starting this frame...
            if crit_stim_feedback_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_stim_feedback_Flanker.frameNStart = frameN  # exact frame index
                crit_stim_feedback_Flanker.tStart = t  # local t and not account for scr refresh
                crit_stim_feedback_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_stim_feedback_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_stim_feedback_Flanker.status = STARTED
                crit_stim_feedback_Flanker.setAutoDraw(True)
            
            # if crit_stim_feedback_Flanker is active this frame...
            if crit_stim_feedback_Flanker.status == STARTED:
                # update params
                pass
            
            # if crit_stim_feedback_Flanker is stopping this frame...
            if crit_stim_feedback_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_stim_feedback_Flanker.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_stim_feedback_Flanker.tStop = t  # not accounting for scr refresh
                    crit_stim_feedback_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_stim_feedback_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    crit_stim_feedback_Flanker.status = FINISHED
                    crit_stim_feedback_Flanker.setAutoDraw(False)
            
            # *crit_resp1_feedback_Flanker* updates
            
            # if crit_resp1_feedback_Flanker is starting this frame...
            if crit_resp1_feedback_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp1_feedback_Flanker.frameNStart = frameN  # exact frame index
                crit_resp1_feedback_Flanker.tStart = t  # local t and not account for scr refresh
                crit_resp1_feedback_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp1_feedback_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp1_feedback_Flanker.status = STARTED
                crit_resp1_feedback_Flanker.setAutoDraw(True)
            
            # if crit_resp1_feedback_Flanker is active this frame...
            if crit_resp1_feedback_Flanker.status == STARTED:
                # update params
                pass
            
            # if crit_resp1_feedback_Flanker is stopping this frame...
            if crit_resp1_feedback_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_resp1_feedback_Flanker.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_resp1_feedback_Flanker.tStop = t  # not accounting for scr refresh
                    crit_resp1_feedback_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_resp1_feedback_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    crit_resp1_feedback_Flanker.status = FINISHED
                    crit_resp1_feedback_Flanker.setAutoDraw(False)
            
            # *crit_resp2_feedback_Flanker* updates
            
            # if crit_resp2_feedback_Flanker is starting this frame...
            if crit_resp2_feedback_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp2_feedback_Flanker.frameNStart = frameN  # exact frame index
                crit_resp2_feedback_Flanker.tStart = t  # local t and not account for scr refresh
                crit_resp2_feedback_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp2_feedback_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp2_feedback_Flanker.status = STARTED
                crit_resp2_feedback_Flanker.setAutoDraw(True)
            
            # if crit_resp2_feedback_Flanker is active this frame...
            if crit_resp2_feedback_Flanker.status == STARTED:
                # update params
                pass
            
            # if crit_resp2_feedback_Flanker is stopping this frame...
            if crit_resp2_feedback_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_resp2_feedback_Flanker.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_resp2_feedback_Flanker.tStop = t  # not accounting for scr refresh
                    crit_resp2_feedback_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_resp2_feedback_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    crit_resp2_feedback_Flanker.status = FINISHED
                    crit_resp2_feedback_Flanker.setAutoDraw(False)
            
            # *crit_feedback_text1_Flanker* updates
            
            # if crit_feedback_text1_Flanker is starting this frame...
            if crit_feedback_text1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback_text1_Flanker.frameNStart = frameN  # exact frame index
                crit_feedback_text1_Flanker.tStart = t  # local t and not account for scr refresh
                crit_feedback_text1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback_text1_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback_text1_Flanker.status = STARTED
                crit_feedback_text1_Flanker.setAutoDraw(True)
            
            # if crit_feedback_text1_Flanker is active this frame...
            if crit_feedback_text1_Flanker.status == STARTED:
                # update params
                pass
            
            # if crit_feedback_text1_Flanker is stopping this frame...
            if crit_feedback_text1_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback_text1_Flanker.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback_text1_Flanker.tStop = t  # not accounting for scr refresh
                    crit_feedback_text1_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback_text1_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback_text1_Flanker.status = FINISHED
                    crit_feedback_text1_Flanker.setAutoDraw(False)
            
            # *crit_feedback_text2_Flanker* updates
            
            # if crit_feedback_text2_Flanker is starting this frame...
            if crit_feedback_text2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback_text2_Flanker.frameNStart = frameN  # exact frame index
                crit_feedback_text2_Flanker.tStart = t  # local t and not account for scr refresh
                crit_feedback_text2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback_text2_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback_text2_Flanker.status = STARTED
                crit_feedback_text2_Flanker.setAutoDraw(True)
            
            # if crit_feedback_text2_Flanker is active this frame...
            if crit_feedback_text2_Flanker.status == STARTED:
                # update params
                pass
            
            # if crit_feedback_text2_Flanker is stopping this frame...
            if crit_feedback_text2_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback_text2_Flanker.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback_text2_Flanker.tStop = t  # not accounting for scr refresh
                    crit_feedback_text2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback_text2_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback_text2_Flanker.status = FINISHED
                    crit_feedback_text2_Flanker.setAutoDraw(False)
            
            # *crit_feedback1_Flanker* updates
            
            # if crit_feedback1_Flanker is starting this frame...
            if crit_feedback1_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback1_Flanker.frameNStart = frameN  # exact frame index
                crit_feedback1_Flanker.tStart = t  # local t and not account for scr refresh
                crit_feedback1_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback1_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback1_Flanker.status = STARTED
                crit_feedback1_Flanker.setAutoDraw(True)
            
            # if crit_feedback1_Flanker is active this frame...
            if crit_feedback1_Flanker.status == STARTED:
                # update params
                pass
            
            # if crit_feedback1_Flanker is stopping this frame...
            if crit_feedback1_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback1_Flanker.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback1_Flanker.tStop = t  # not accounting for scr refresh
                    crit_feedback1_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback1_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback1_Flanker.status = FINISHED
                    crit_feedback1_Flanker.setAutoDraw(False)
            
            # *crit_feedback2_Flanker* updates
            
            # if crit_feedback2_Flanker is starting this frame...
            if crit_feedback2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback2_Flanker.frameNStart = frameN  # exact frame index
                crit_feedback2_Flanker.tStart = t  # local t and not account for scr refresh
                crit_feedback2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback2_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback2_Flanker.status = STARTED
                crit_feedback2_Flanker.setAutoDraw(True)
            
            # if crit_feedback2_Flanker is active this frame...
            if crit_feedback2_Flanker.status == STARTED:
                # update params
                pass
            
            # if crit_feedback2_Flanker is stopping this frame...
            if crit_feedback2_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback2_Flanker.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback2_Flanker.tStop = t  # not accounting for scr refresh
                    crit_feedback2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback2_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback2_Flanker.status = FINISHED
                    crit_feedback2_Flanker.setAutoDraw(False)
            
            # *crit_score_heading2_Flanker* updates
            
            # if crit_score_heading2_Flanker is starting this frame...
            if crit_score_heading2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_heading2_Flanker.frameNStart = frameN  # exact frame index
                crit_score_heading2_Flanker.tStart = t  # local t and not account for scr refresh
                crit_score_heading2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_heading2_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_heading2_Flanker.status = STARTED
                crit_score_heading2_Flanker.setAutoDraw(True)
            
            # if crit_score_heading2_Flanker is active this frame...
            if crit_score_heading2_Flanker.status == STARTED:
                # update params
                pass
            
            # if crit_score_heading2_Flanker is stopping this frame...
            if crit_score_heading2_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_score_heading2_Flanker.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_score_heading2_Flanker.tStop = t  # not accounting for scr refresh
                    crit_score_heading2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_score_heading2_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    crit_score_heading2_Flanker.status = FINISHED
                    crit_score_heading2_Flanker.setAutoDraw(False)
            
            # *crit_score_value2_Flanker* updates
            
            # if crit_score_value2_Flanker is starting this frame...
            if crit_score_value2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_value2_Flanker.frameNStart = frameN  # exact frame index
                crit_score_value2_Flanker.tStart = t  # local t and not account for scr refresh
                crit_score_value2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_value2_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_value2_Flanker.status = STARTED
                crit_score_value2_Flanker.setAutoDraw(True)
            
            # if crit_score_value2_Flanker is active this frame...
            if crit_score_value2_Flanker.status == STARTED:
                # update params
                pass
            
            # if crit_score_value2_Flanker is stopping this frame...
            if crit_score_value2_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_score_value2_Flanker.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_score_value2_Flanker.tStop = t  # not accounting for scr refresh
                    crit_score_value2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_score_value2_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    crit_score_value2_Flanker.status = FINISHED
                    crit_score_value2_Flanker.setAutoDraw(False)
            
            # *crit_time_remaining2_Flanker* updates
            
            # if crit_time_remaining2_Flanker is starting this frame...
            if crit_time_remaining2_Flanker.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                crit_time_remaining2_Flanker.frameNStart = frameN  # exact frame index
                crit_time_remaining2_Flanker.tStart = t  # local t and not account for scr refresh
                crit_time_remaining2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_time_remaining2_Flanker, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_time_remaining2_Flanker.status = STARTED
                crit_time_remaining2_Flanker.setAutoDraw(True)
            
            # if crit_time_remaining2_Flanker is active this frame...
            if crit_time_remaining2_Flanker.status == STARTED:
                # update params
                crit_time_remaining2_Flanker.setProgress(timeRemaining, log=False)
            
            # if crit_time_remaining2_Flanker is stopping this frame...
            if crit_time_remaining2_Flanker.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_time_remaining2_Flanker.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_time_remaining2_Flanker.tStop = t  # not accounting for scr refresh
                    crit_time_remaining2_Flanker.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_time_remaining2_Flanker.frameNStop = frameN  # exact frame index
                    # update status
                    crit_time_remaining2_Flanker.status = FINISHED
                    crit_time_remaining2_Flanker.setAutoDraw(False)
            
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
                    currentRoutine=crit_feedback_Flanker,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                crit_feedback_Flanker.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if crit_feedback_Flanker.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in crit_feedback_Flanker.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "crit_feedback_Flanker" ---
        for thisComponent in crit_feedback_Flanker.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for crit_feedback_Flanker
        crit_feedback_Flanker.tStop = globalClock.getTime(format='float')
        crit_feedback_Flanker.tStopRefresh = tThisFlipGlobal
        # Run 'End Routine' code from crit_feedback_data_Flanker
        # Store trial type data
        if trialClock.getTime() <= crit_time:
            if ACC:
                if trial_type == "Fully_Congruent":
                    Fully_Congruent_Correct += 1
                if trial_type == "Fully_Incongruent":
                    Fully_Incongruent_Correct += 1
                if trial_type == "StimCongruent_RespIncongruent":
                    StimCongruent_RespIncongruent_Correct += 1
                if trial_type == "StimIncongruent_RespCongruent":
                    StimIncongruent_RespCongruent_Correct += 1
            elif not ACC:
                if trial_type == "Fully_Congruent":
                    Fully_Congruent_Incorrect += 1
                if trial_type == "Fully_Incongruent":
                    Fully_Incongruent_Incorrect += 1
                if trial_type == "StimCongruent_RespIncongruent":
                    StimCongruent_RespIncongruent_Incorrect += 1
                if trial_type == "StimIncongruent_RespCongruent":
                    StimIncongruent_RespCongruent_Incorrect += 1
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if crit_feedback_Flanker.maxDurationReached:
            routineTimer.addTime(-crit_feedback_Flanker.maxDuration)
        elif crit_feedback_Flanker.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        # mark thisCritical_loop_Flanker as finished
        if hasattr(thisCritical_loop_Flanker, 'status'):
            thisCritical_loop_Flanker.status = FINISHED
        # if awaiting a pause, pause now
        if critical_loop_Flanker.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            critical_loop_Flanker.status = STARTED
        thisExp.nextEntry()
        
    # completed 999.0 repeats of 'critical_loop_Flanker'
    critical_loop_Flanker.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "finished_Flanker" ---
    # create an object to store info about Routine finished_Flanker
    finished_Flanker = data.Routine(
        name='finished_Flanker',
        components=[finished_text_Flanker, finished_text2_Flanker, final_score_Flanker, final_score_vlaue_Flanker, begin_Simon],
    )
    finished_Flanker.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from skipCode9_Flanker
    if skipFlanker == True:
        continueRoutine = False
    final_score_vlaue_Flanker.setText(score)
    # Run 'Begin Routine' code from save_final_data_Flanker
    #Save final scores
    thisExp.addData("Fully Congruent Correct",Fully_Congruent_Correct)
    thisExp.addData("Fully Congruent Incorrect",Fully_Congruent_Incorrect)
    
    thisExp.addData("Fully Incongruent Correct",Fully_Incongruent_Correct)
    thisExp.addData("Fully Incongruent Incorrect",Fully_Incongruent_Incorrect)
    
    thisExp.addData("StimCongruent RespIncongruent Correct",StimCongruent_RespIncongruent_Correct)
    thisExp.addData("StimCongruent RespIncongruent Incorrect",StimCongruent_RespIncongruent_Incorrect)
    
    thisExp.addData("StimIncongruent RespCongruent Correct",StimIncongruent_RespCongruent_Correct)
    thisExp.addData("StimIncongruent RespCongruent Incorrect",StimIncongruent_RespCongruent_Incorrect)
    
    total_correct = Fully_Congruent_Correct + Fully_Incongruent_Correct + StimCongruent_RespIncongruent_Correct + StimIncongruent_RespCongruent_Correct
    total_incorrect = Fully_Congruent_Incorrect + Fully_Incongruent_Incorrect + StimCongruent_RespIncongruent_Incorrect + StimIncongruent_RespCongruent_Incorrect
    
    thisExp.addData("Total Correct",total_correct)
    thisExp.addData("Total Incorrect",total_incorrect)
    
    thisExp.addData("Final Score",score)
    thisExp.addData("PracRepeats",PracRepeats)
    
    # Save completion time
    CompletionTime = runningClock.getTime() / 60
    thisExp.addData("Completion Time",CompletionTime)
    thisExp.addData("Task","Flanker")
    
    # create starting attributes for begin_Simon
    begin_Simon.keys = []
    begin_Simon.rt = []
    _begin_Simon_allKeys = []
    # store start times for finished_Flanker
    finished_Flanker.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    finished_Flanker.tStart = globalClock.getTime(format='float')
    finished_Flanker.status = STARTED
    finished_Flanker.maxDuration = None
    # keep track of which components have finished
    finished_FlankerComponents = finished_Flanker.components
    for thisComponent in finished_Flanker.components:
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
    
    # --- Run Routine "finished_Flanker" ---
    thisExp.currentRoutine = finished_Flanker
    finished_Flanker.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *finished_text_Flanker* updates
        
        # if finished_text_Flanker is starting this frame...
        if finished_text_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            finished_text_Flanker.frameNStart = frameN  # exact frame index
            finished_text_Flanker.tStart = t  # local t and not account for scr refresh
            finished_text_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(finished_text_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            finished_text_Flanker.status = STARTED
            finished_text_Flanker.setAutoDraw(True)
        
        # if finished_text_Flanker is active this frame...
        if finished_text_Flanker.status == STARTED:
            # update params
            pass
        
        # *finished_text2_Flanker* updates
        
        # if finished_text2_Flanker is starting this frame...
        if finished_text2_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            finished_text2_Flanker.frameNStart = frameN  # exact frame index
            finished_text2_Flanker.tStart = t  # local t and not account for scr refresh
            finished_text2_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(finished_text2_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            finished_text2_Flanker.status = STARTED
            finished_text2_Flanker.setAutoDraw(True)
        
        # if finished_text2_Flanker is active this frame...
        if finished_text2_Flanker.status == STARTED:
            # update params
            pass
        
        # *final_score_Flanker* updates
        
        # if final_score_Flanker is starting this frame...
        if final_score_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            final_score_Flanker.frameNStart = frameN  # exact frame index
            final_score_Flanker.tStart = t  # local t and not account for scr refresh
            final_score_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(final_score_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            final_score_Flanker.status = STARTED
            final_score_Flanker.setAutoDraw(True)
        
        # if final_score_Flanker is active this frame...
        if final_score_Flanker.status == STARTED:
            # update params
            pass
        
        # *final_score_vlaue_Flanker* updates
        
        # if final_score_vlaue_Flanker is starting this frame...
        if final_score_vlaue_Flanker.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            final_score_vlaue_Flanker.frameNStart = frameN  # exact frame index
            final_score_vlaue_Flanker.tStart = t  # local t and not account for scr refresh
            final_score_vlaue_Flanker.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(final_score_vlaue_Flanker, 'tStartRefresh')  # time at next scr refresh
            # update status
            final_score_vlaue_Flanker.status = STARTED
            final_score_vlaue_Flanker.setAutoDraw(True)
        
        # if final_score_vlaue_Flanker is active this frame...
        if final_score_vlaue_Flanker.status == STARTED:
            # update params
            pass
        
        # *begin_Simon* updates
        
        # if begin_Simon is starting this frame...
        if begin_Simon.status == NOT_STARTED and t >= 0.5-frameTolerance:
            # keep track of start time/frame for later
            begin_Simon.frameNStart = frameN  # exact frame index
            begin_Simon.tStart = t  # local t and not account for scr refresh
            begin_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(begin_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            begin_Simon.status = STARTED
            # keyboard checking is just starting
            begin_Simon.clock.reset()  # now t=0
        if begin_Simon.status == STARTED:
            theseKeys = begin_Simon.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _begin_Simon_allKeys.extend(theseKeys)
            if len(_begin_Simon_allKeys):
                begin_Simon.keys = _begin_Simon_allKeys[-1].name  # just the last key pressed
                begin_Simon.rt = _begin_Simon_allKeys[-1].rt
                begin_Simon.duration = _begin_Simon_allKeys[-1].duration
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
                currentRoutine=finished_Flanker,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            finished_Flanker.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if finished_Flanker.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in finished_Flanker.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "finished_Flanker" ---
    for thisComponent in finished_Flanker.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for finished_Flanker
    finished_Flanker.tStop = globalClock.getTime(format='float')
    finished_Flanker.tStopRefresh = tThisFlipGlobal
    # Run 'End Routine' code from save_final_data_Flanker
    # Reset variables
    Trial = 0
    ACC = 0
    score = 0
    pass_prac = 0
    time_out = 0
    
    Fully_Congruent_Correct = 0
    Fully_Incongruent_Correct = 0
    StimCongruent_RespIncongruent_Correct = 0
    StimIncongruent_RespCongruent_Correct = 0
    
    Fully_Congruent_Incorrect = 0
    Fully_Incongruent_Incorrect = 0
    StimCongruent_RespIncongruent_Incorrect = 0
    StimIncongruent_RespCongruent_Incorrect = 0
    
    PracRepeats = 0
    thisExp.nextEntry()
    # the Routine "finished_Flanker" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "prac_instructions_Simon" ---
    # create an object to store info about Routine prac_instructions_Simon
    prac_instructions_Simon = data.Routine(
        name='prac_instructions_Simon',
        components=[prac_instructions1_Simon, prac_instructions2_Simon, prac_instructions3_Simon, prac_instructions4_Simon, prac_example_stim1_Simon, prac_example_stim2_Simon, prac_example_resp1_Simon, prac_example_resp2_Simon, prac_example_feedback1_Simon, prac_example_feedback2_Simon, begin_prac_Simon],
    )
    prac_instructions_Simon.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # create starting attributes for begin_prac_Simon
    begin_prac_Simon.keys = []
    begin_prac_Simon.rt = []
    _begin_prac_Simon_allKeys = []
    # Run 'Begin Routine' code from runningClock_Simon
    runningClock.reset()
    # store start times for prac_instructions_Simon
    prac_instructions_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    prac_instructions_Simon.tStart = globalClock.getTime(format='float')
    prac_instructions_Simon.status = STARTED
    prac_instructions_Simon.maxDuration = None
    # keep track of which components have finished
    prac_instructions_SimonComponents = prac_instructions_Simon.components
    for thisComponent in prac_instructions_Simon.components:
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
    
    # --- Run Routine "prac_instructions_Simon" ---
    thisExp.currentRoutine = prac_instructions_Simon
    prac_instructions_Simon.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *prac_instructions1_Simon* updates
        
        # if prac_instructions1_Simon is starting this frame...
        if prac_instructions1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions1_Simon.frameNStart = frameN  # exact frame index
            prac_instructions1_Simon.tStart = t  # local t and not account for scr refresh
            prac_instructions1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions1_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions1_Simon.status = STARTED
            prac_instructions1_Simon.setAutoDraw(True)
        
        # if prac_instructions1_Simon is active this frame...
        if prac_instructions1_Simon.status == STARTED:
            # update params
            pass
        
        # *prac_instructions2_Simon* updates
        
        # if prac_instructions2_Simon is starting this frame...
        if prac_instructions2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions2_Simon.frameNStart = frameN  # exact frame index
            prac_instructions2_Simon.tStart = t  # local t and not account for scr refresh
            prac_instructions2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions2_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions2_Simon.status = STARTED
            prac_instructions2_Simon.setAutoDraw(True)
        
        # if prac_instructions2_Simon is active this frame...
        if prac_instructions2_Simon.status == STARTED:
            # update params
            pass
        
        # *prac_instructions3_Simon* updates
        
        # if prac_instructions3_Simon is starting this frame...
        if prac_instructions3_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions3_Simon.frameNStart = frameN  # exact frame index
            prac_instructions3_Simon.tStart = t  # local t and not account for scr refresh
            prac_instructions3_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions3_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions3_Simon.status = STARTED
            prac_instructions3_Simon.setAutoDraw(True)
        
        # if prac_instructions3_Simon is active this frame...
        if prac_instructions3_Simon.status == STARTED:
            # update params
            pass
        
        # *prac_instructions4_Simon* updates
        
        # if prac_instructions4_Simon is starting this frame...
        if prac_instructions4_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_instructions4_Simon.frameNStart = frameN  # exact frame index
            prac_instructions4_Simon.tStart = t  # local t and not account for scr refresh
            prac_instructions4_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_instructions4_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_instructions4_Simon.status = STARTED
            prac_instructions4_Simon.setAutoDraw(True)
        
        # if prac_instructions4_Simon is active this frame...
        if prac_instructions4_Simon.status == STARTED:
            # update params
            pass
        
        # *prac_example_stim1_Simon* updates
        
        # if prac_example_stim1_Simon is starting this frame...
        if prac_example_stim1_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_stim1_Simon.frameNStart = frameN  # exact frame index
            prac_example_stim1_Simon.tStart = t  # local t and not account for scr refresh
            prac_example_stim1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_stim1_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_stim1_Simon.status = STARTED
            prac_example_stim1_Simon.setAutoDraw(True)
        
        # if prac_example_stim1_Simon is active this frame...
        if prac_example_stim1_Simon.status == STARTED:
            # update params
            pass
        
        # *prac_example_stim2_Simon* updates
        
        # if prac_example_stim2_Simon is starting this frame...
        if prac_example_stim2_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_stim2_Simon.frameNStart = frameN  # exact frame index
            prac_example_stim2_Simon.tStart = t  # local t and not account for scr refresh
            prac_example_stim2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_stim2_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_stim2_Simon.status = STARTED
            prac_example_stim2_Simon.setAutoDraw(True)
        
        # if prac_example_stim2_Simon is active this frame...
        if prac_example_stim2_Simon.status == STARTED:
            # update params
            pass
        
        # *prac_example_resp1_Simon* updates
        
        # if prac_example_resp1_Simon is starting this frame...
        if prac_example_resp1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_resp1_Simon.frameNStart = frameN  # exact frame index
            prac_example_resp1_Simon.tStart = t  # local t and not account for scr refresh
            prac_example_resp1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_resp1_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_resp1_Simon.status = STARTED
            prac_example_resp1_Simon.setAutoDraw(True)
        
        # if prac_example_resp1_Simon is active this frame...
        if prac_example_resp1_Simon.status == STARTED:
            # update params
            pass
        
        # *prac_example_resp2_Simon* updates
        
        # if prac_example_resp2_Simon is starting this frame...
        if prac_example_resp2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_resp2_Simon.frameNStart = frameN  # exact frame index
            prac_example_resp2_Simon.tStart = t  # local t and not account for scr refresh
            prac_example_resp2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_resp2_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_resp2_Simon.status = STARTED
            prac_example_resp2_Simon.setAutoDraw(True)
        
        # if prac_example_resp2_Simon is active this frame...
        if prac_example_resp2_Simon.status == STARTED:
            # update params
            pass
        
        # *prac_example_feedback1_Simon* updates
        
        # if prac_example_feedback1_Simon is starting this frame...
        if prac_example_feedback1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_feedback1_Simon.frameNStart = frameN  # exact frame index
            prac_example_feedback1_Simon.tStart = t  # local t and not account for scr refresh
            prac_example_feedback1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_feedback1_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_feedback1_Simon.status = STARTED
            prac_example_feedback1_Simon.setAutoDraw(True)
        
        # if prac_example_feedback1_Simon is active this frame...
        if prac_example_feedback1_Simon.status == STARTED:
            # update params
            pass
        
        # *prac_example_feedback2_Simon* updates
        
        # if prac_example_feedback2_Simon is starting this frame...
        if prac_example_feedback2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            prac_example_feedback2_Simon.frameNStart = frameN  # exact frame index
            prac_example_feedback2_Simon.tStart = t  # local t and not account for scr refresh
            prac_example_feedback2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(prac_example_feedback2_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            prac_example_feedback2_Simon.status = STARTED
            prac_example_feedback2_Simon.setAutoDraw(True)
        
        # if prac_example_feedback2_Simon is active this frame...
        if prac_example_feedback2_Simon.status == STARTED:
            # update params
            pass
        
        # *begin_prac_Simon* updates
        
        # if begin_prac_Simon is starting this frame...
        if begin_prac_Simon.status == NOT_STARTED and t >= 3-frameTolerance:
            # keep track of start time/frame for later
            begin_prac_Simon.frameNStart = frameN  # exact frame index
            begin_prac_Simon.tStart = t  # local t and not account for scr refresh
            begin_prac_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(begin_prac_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            begin_prac_Simon.status = STARTED
            # keyboard checking is just starting
            begin_prac_Simon.clock.reset()  # now t=0
        if begin_prac_Simon.status == STARTED:
            theseKeys = begin_prac_Simon.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _begin_prac_Simon_allKeys.extend(theseKeys)
            if len(_begin_prac_Simon_allKeys):
                begin_prac_Simon.keys = _begin_prac_Simon_allKeys[-1].name  # just the last key pressed
                begin_prac_Simon.rt = _begin_prac_Simon_allKeys[-1].rt
                begin_prac_Simon.duration = _begin_prac_Simon_allKeys[-1].duration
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
                currentRoutine=prac_instructions_Simon,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            prac_instructions_Simon.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if prac_instructions_Simon.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in prac_instructions_Simon.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "prac_instructions_Simon" ---
    for thisComponent in prac_instructions_Simon.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for prac_instructions_Simon
    prac_instructions_Simon.tStop = globalClock.getTime(format='float')
    prac_instructions_Simon.tStopRefresh = tThisFlipGlobal
    # check responses
    if begin_prac_Simon.keys in ['', [], None]:  # No response was made
        begin_prac_Simon.keys = None
    thisExp.addData('begin_prac_Simon.keys',begin_prac_Simon.keys)
    if begin_prac_Simon.keys != None:  # we had a response
        thisExp.addData('begin_prac_Simon.rt', begin_prac_Simon.rt)
        thisExp.addData('begin_prac_Simon.duration', begin_prac_Simon.duration)
    thisExp.nextEntry()
    # the Routine "prac_instructions_Simon" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # set up handler to look after randomisation of conditions etc
    prac_repeat_Simon = data.TrialHandler2(
        name='prac_repeat_Simon',
        nReps=999.0, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(prac_repeat_Simon)  # add the loop to the experiment
    thisPrac_repeat_Simon = prac_repeat_Simon.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisPrac_repeat_Simon.rgb)
    if thisPrac_repeat_Simon != None:
        for paramName in thisPrac_repeat_Simon:
            globals()[paramName] = thisPrac_repeat_Simon[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisPrac_repeat_Simon in prac_repeat_Simon:
        prac_repeat_Simon.status = STARTED
        if hasattr(thisPrac_repeat_Simon, 'status'):
            thisPrac_repeat_Simon.status = STARTED
        currentLoop = prac_repeat_Simon
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisPrac_repeat_Simon.rgb)
        if thisPrac_repeat_Simon != None:
            for paramName in thisPrac_repeat_Simon:
                globals()[paramName] = thisPrac_repeat_Simon[paramName]
        
        # --- Prepare to start Routine "prac_countdown_Simon" ---
        # create an object to store info about Routine prac_countdown_Simon
        prac_countdown_Simon = data.Routine(
            name='prac_countdown_Simon',
            components=[pracCount3_Simon, pracCount2_Simon, pracCount1_Simon, pracCount_heading_Simon],
        )
        prac_countdown_Simon.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from TrackPracReps_Simon
        PracRepeats += 1
        
        # store start times for prac_countdown_Simon
        prac_countdown_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        prac_countdown_Simon.tStart = globalClock.getTime(format='float')
        prac_countdown_Simon.status = STARTED
        prac_countdown_Simon.maxDuration = None
        # keep track of which components have finished
        prac_countdown_SimonComponents = prac_countdown_Simon.components
        for thisComponent in prac_countdown_Simon.components:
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
        
        # --- Run Routine "prac_countdown_Simon" ---
        thisExp.currentRoutine = prac_countdown_Simon
        prac_countdown_Simon.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 3.0:
            # if trial has changed, end Routine now
            if hasattr(thisPrac_repeat_Simon, 'status') and thisPrac_repeat_Simon.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *pracCount3_Simon* updates
            
            # if pracCount3_Simon is starting this frame...
            if pracCount3_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                pracCount3_Simon.frameNStart = frameN  # exact frame index
                pracCount3_Simon.tStart = t  # local t and not account for scr refresh
                pracCount3_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount3_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount3_Simon.status = STARTED
                pracCount3_Simon.setAutoDraw(True)
            
            # if pracCount3_Simon is active this frame...
            if pracCount3_Simon.status == STARTED:
                # update params
                pass
            
            # if pracCount3_Simon is stopping this frame...
            if pracCount3_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount3_Simon.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount3_Simon.tStop = t  # not accounting for scr refresh
                    pracCount3_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount3_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount3_Simon.status = FINISHED
                    pracCount3_Simon.setAutoDraw(False)
            
            # *pracCount2_Simon* updates
            
            # if pracCount2_Simon is starting this frame...
            if pracCount2_Simon.status == NOT_STARTED and t >= 1.0-frameTolerance:
                # keep track of start time/frame for later
                pracCount2_Simon.frameNStart = frameN  # exact frame index
                pracCount2_Simon.tStart = t  # local t and not account for scr refresh
                pracCount2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount2_Simon.status = STARTED
                pracCount2_Simon.setAutoDraw(True)
            
            # if pracCount2_Simon is active this frame...
            if pracCount2_Simon.status == STARTED:
                # update params
                pass
            
            # if pracCount2_Simon is stopping this frame...
            if pracCount2_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount2_Simon.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount2_Simon.tStop = t  # not accounting for scr refresh
                    pracCount2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount2_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount2_Simon.status = FINISHED
                    pracCount2_Simon.setAutoDraw(False)
            
            # *pracCount1_Simon* updates
            
            # if pracCount1_Simon is starting this frame...
            if pracCount1_Simon.status == NOT_STARTED and t >= 2-frameTolerance:
                # keep track of start time/frame for later
                pracCount1_Simon.frameNStart = frameN  # exact frame index
                pracCount1_Simon.tStart = t  # local t and not account for scr refresh
                pracCount1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount1_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount1_Simon.status = STARTED
                pracCount1_Simon.setAutoDraw(True)
            
            # if pracCount1_Simon is active this frame...
            if pracCount1_Simon.status == STARTED:
                # update params
                pass
            
            # if pracCount1_Simon is stopping this frame...
            if pracCount1_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount1_Simon.tStartRefresh + 1.0-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount1_Simon.tStop = t  # not accounting for scr refresh
                    pracCount1_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount1_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount1_Simon.status = FINISHED
                    pracCount1_Simon.setAutoDraw(False)
            
            # *pracCount_heading_Simon* updates
            
            # if pracCount_heading_Simon is starting this frame...
            if pracCount_heading_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                pracCount_heading_Simon.frameNStart = frameN  # exact frame index
                pracCount_heading_Simon.tStart = t  # local t and not account for scr refresh
                pracCount_heading_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(pracCount_heading_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                pracCount_heading_Simon.status = STARTED
                pracCount_heading_Simon.setAutoDraw(True)
            
            # if pracCount_heading_Simon is active this frame...
            if pracCount_heading_Simon.status == STARTED:
                # update params
                pass
            
            # if pracCount_heading_Simon is stopping this frame...
            if pracCount_heading_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > pracCount_heading_Simon.tStartRefresh + 3-frameTolerance:
                    # keep track of stop time/frame for later
                    pracCount_heading_Simon.tStop = t  # not accounting for scr refresh
                    pracCount_heading_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    pracCount_heading_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    pracCount_heading_Simon.status = FINISHED
                    pracCount_heading_Simon.setAutoDraw(False)
            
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
                    currentRoutine=prac_countdown_Simon,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                prac_countdown_Simon.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if prac_countdown_Simon.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in prac_countdown_Simon.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "prac_countdown_Simon" ---
        for thisComponent in prac_countdown_Simon.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for prac_countdown_Simon
        prac_countdown_Simon.tStop = globalClock.getTime(format='float')
        prac_countdown_Simon.tStopRefresh = tThisFlipGlobal
        # Run 'End Routine' code from trialClock_Simon
        trialClock.reset()
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if prac_countdown_Simon.maxDurationReached:
            routineTimer.addTime(-prac_countdown_Simon.maxDuration)
        elif prac_countdown_Simon.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-3.000000)
        
        # set up handler to look after randomisation of conditions etc
        practice_loop_Simon = data.TrialHandler2(
            name='practice_loop_Simon',
            nReps=999.0, 
            method='random', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=data.importConditions('stim/stim_sheet_Simon.xlsx'), 
            seed=None, 
            isTrials=True, 
        )
        thisExp.addLoop(practice_loop_Simon)  # add the loop to the experiment
        thisPractice_loop_Simon = practice_loop_Simon.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisPractice_loop_Simon.rgb)
        if thisPractice_loop_Simon != None:
            for paramName in thisPractice_loop_Simon:
                globals()[paramName] = thisPractice_loop_Simon[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisPractice_loop_Simon in practice_loop_Simon:
            practice_loop_Simon.status = STARTED
            if hasattr(thisPractice_loop_Simon, 'status'):
                thisPractice_loop_Simon.status = STARTED
            currentLoop = practice_loop_Simon
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisPractice_loop_Simon.rgb)
            if thisPractice_loop_Simon != None:
                for paramName in thisPractice_loop_Simon:
                    globals()[paramName] = thisPractice_loop_Simon[paramName]
            
            # --- Prepare to start Routine "prac_trials_Simon" ---
            # create an object to store info about Routine prac_trials_Simon
            prac_trials_Simon = data.Routine(
                name='prac_trials_Simon',
                components=[prac_stim1_Simon, prac_stim2_Simon, prac_resp1_Simon, prac_resp2_Simon, prac_resp_Simon, prac_score_heading_Simon, prac_score_value_Simon, prac_time_remaining1_Simon],
            )
            prac_trials_Simon.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            prac_stim1_Simon.setImage(stim)
            prac_stim2_Simon.setImage(stim2)
            prac_resp1_Simon.setImage(resp1)
            prac_resp2_Simon.setImage(resp2)
            # create starting attributes for prac_resp_Simon
            prac_resp_Simon.keys = []
            prac_resp_Simon.rt = []
            _prac_resp_Simon_allKeys = []
            prac_score_value_Simon.setText(score)
            # Run 'Begin Routine' code from time_out_code_Simon
            time_out = 0
            # store start times for prac_trials_Simon
            prac_trials_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            prac_trials_Simon.tStart = globalClock.getTime(format='float')
            prac_trials_Simon.status = STARTED
            prac_trials_Simon.maxDuration = prac_timeLimit
            # keep track of which components have finished
            prac_trials_SimonComponents = prac_trials_Simon.components
            for thisComponent in prac_trials_Simon.components:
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
            
            # --- Run Routine "prac_trials_Simon" ---
            thisExp.currentRoutine = prac_trials_Simon
            prac_trials_Simon.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop_Simon, 'status') and thisPractice_loop_Simon.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # is it time to end the Routine? (based on local clock)
                if tThisFlip > prac_trials_Simon.maxDuration-frameTolerance:
                    prac_trials_Simon.maxDurationReached = True
                    continueRoutine = False
                # Run 'Each Frame' code from prac_timer_Simon
                if trialClock.getTime() > prac_time:
                    continueRoutine = False
                    practice_loop_Simon.finished = True
                
                # Time progress bar
                timeRemaining = 1 - (trialClock.getTime() / prac_time)
                if timeRemaining < 0:
                    timeRemaining = 0
                
                # *prac_stim1_Simon* updates
                
                # if prac_stim1_Simon is starting this frame...
                if prac_stim1_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_stim1_Simon.frameNStart = frameN  # exact frame index
                    prac_stim1_Simon.tStart = t  # local t and not account for scr refresh
                    prac_stim1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_stim1_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_stim1_Simon.status = STARTED
                    prac_stim1_Simon.setAutoDraw(True)
                
                # if prac_stim1_Simon is active this frame...
                if prac_stim1_Simon.status == STARTED:
                    # update params
                    pass
                
                # *prac_stim2_Simon* updates
                
                # if prac_stim2_Simon is starting this frame...
                if prac_stim2_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_stim2_Simon.frameNStart = frameN  # exact frame index
                    prac_stim2_Simon.tStart = t  # local t and not account for scr refresh
                    prac_stim2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_stim2_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_stim2_Simon.status = STARTED
                    prac_stim2_Simon.setAutoDraw(True)
                
                # if prac_stim2_Simon is active this frame...
                if prac_stim2_Simon.status == STARTED:
                    # update params
                    pass
                
                # *prac_resp1_Simon* updates
                
                # if prac_resp1_Simon is starting this frame...
                if prac_resp1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp1_Simon.frameNStart = frameN  # exact frame index
                    prac_resp1_Simon.tStart = t  # local t and not account for scr refresh
                    prac_resp1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp1_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp1_Simon.status = STARTED
                    prac_resp1_Simon.setAutoDraw(True)
                
                # if prac_resp1_Simon is active this frame...
                if prac_resp1_Simon.status == STARTED:
                    # update params
                    pass
                
                # *prac_resp2_Simon* updates
                
                # if prac_resp2_Simon is starting this frame...
                if prac_resp2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp2_Simon.frameNStart = frameN  # exact frame index
                    prac_resp2_Simon.tStart = t  # local t and not account for scr refresh
                    prac_resp2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp2_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp2_Simon.status = STARTED
                    prac_resp2_Simon.setAutoDraw(True)
                
                # if prac_resp2_Simon is active this frame...
                if prac_resp2_Simon.status == STARTED:
                    # update params
                    pass
                
                # *prac_resp_Simon* updates
                
                # if prac_resp_Simon is starting this frame...
                if prac_resp_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp_Simon.frameNStart = frameN  # exact frame index
                    prac_resp_Simon.tStart = t  # local t and not account for scr refresh
                    prac_resp_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp_Simon.status = STARTED
                    # keyboard checking is just starting
                    prac_resp_Simon.clock.reset()  # now t=0
                if prac_resp_Simon.status == STARTED:
                    theseKeys = prac_resp_Simon.getKeys(keyList=['q','p'], ignoreKeys=["escape"], waitRelease=False)
                    _prac_resp_Simon_allKeys.extend(theseKeys)
                    if len(_prac_resp_Simon_allKeys):
                        prac_resp_Simon.keys = _prac_resp_Simon_allKeys[-1].name  # just the last key pressed
                        prac_resp_Simon.rt = _prac_resp_Simon_allKeys[-1].rt
                        prac_resp_Simon.duration = _prac_resp_Simon_allKeys[-1].duration
                        # a response ends the routine
                        continueRoutine = False
                
                # *prac_score_heading_Simon* updates
                
                # if prac_score_heading_Simon is starting this frame...
                if prac_score_heading_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_heading_Simon.frameNStart = frameN  # exact frame index
                    prac_score_heading_Simon.tStart = t  # local t and not account for scr refresh
                    prac_score_heading_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_heading_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_heading_Simon.status = STARTED
                    prac_score_heading_Simon.setAutoDraw(True)
                
                # if prac_score_heading_Simon is active this frame...
                if prac_score_heading_Simon.status == STARTED:
                    # update params
                    pass
                
                # *prac_score_value_Simon* updates
                
                # if prac_score_value_Simon is starting this frame...
                if prac_score_value_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_value_Simon.frameNStart = frameN  # exact frame index
                    prac_score_value_Simon.tStart = t  # local t and not account for scr refresh
                    prac_score_value_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_value_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_value_Simon.status = STARTED
                    prac_score_value_Simon.setAutoDraw(True)
                
                # if prac_score_value_Simon is active this frame...
                if prac_score_value_Simon.status == STARTED:
                    # update params
                    pass
                
                # *prac_time_remaining1_Simon* updates
                
                # if prac_time_remaining1_Simon is starting this frame...
                if prac_time_remaining1_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_time_remaining1_Simon.frameNStart = frameN  # exact frame index
                    prac_time_remaining1_Simon.tStart = t  # local t and not account for scr refresh
                    prac_time_remaining1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_time_remaining1_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_time_remaining1_Simon.status = STARTED
                    prac_time_remaining1_Simon.setAutoDraw(True)
                
                # if prac_time_remaining1_Simon is active this frame...
                if prac_time_remaining1_Simon.status == STARTED:
                    # update params
                    prac_time_remaining1_Simon.setProgress(timeRemaining, log=False)
                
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
                        currentRoutine=prac_trials_Simon,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    prac_trials_Simon.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if prac_trials_Simon.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in prac_trials_Simon.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "prac_trials_Simon" ---
            for thisComponent in prac_trials_Simon.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for prac_trials_Simon
            prac_trials_Simon.tStop = globalClock.getTime(format='float')
            prac_trials_Simon.tStopRefresh = tThisFlipGlobal
            # Run 'End Routine' code from time_out_code_Simon
            if not prac_resp_Simon.keys:
                time_out = 1 #Timed out
            else:
                time_out = 0
            # the Routine "prac_trials_Simon" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # --- Prepare to start Routine "tooSlow_Simon" ---
            # create an object to store info about Routine tooSlow_Simon
            tooSlow_Simon = data.Routine(
                name='tooSlow_Simon',
                components=[go_faster_Simon, timeOut_score_Simon, prac_time_remaining2_Simon, prac_score_heading2_Simon, prac_score_value2_Simon],
            )
            tooSlow_Simon.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from timeOut_score_data_Simon
            RESP = prac_resp_Simon.keys
            RT = prac_resp_Simon.rt
            
            if trialClock.getTime() <= prac_time and time_out == 1:
                # Play SFX
                incorrect_sound.setVolume(1)
                incorrect_sound.play()
                # Set values
                ACC = 0
                score -= 1
                # Save data
                thisExp.addData("RESP",RESP)
                thisExp.addData("RT",RT)
                thisExp.addData("Timed Out", time_out)
                thisExp.addData("Score",score)
                thisExp.addData("ACC",ACC)
                thisExp.addData("PRACRIT","Prac")
                thisExp.addData("Task","Simon")
            prac_score_value2_Simon.setText(score)
            # store start times for tooSlow_Simon
            tooSlow_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            tooSlow_Simon.tStart = globalClock.getTime(format='float')
            tooSlow_Simon.status = STARTED
            tooSlow_Simon.maxDuration = None
            # skip Routine tooSlow_Simon if its 'Skip if' condition is True
            tooSlow_Simon.skipped = continueRoutine and not (time_out == 0)
            continueRoutine = tooSlow_Simon.skipped
            # keep track of which components have finished
            tooSlow_SimonComponents = tooSlow_Simon.components
            for thisComponent in tooSlow_Simon.components:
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
            
            # --- Run Routine "tooSlow_Simon" ---
            thisExp.currentRoutine = tooSlow_Simon
            tooSlow_Simon.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 1.0:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop_Simon, 'status') and thisPractice_loop_Simon.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *go_faster_Simon* updates
                
                # if go_faster_Simon is starting this frame...
                if go_faster_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    go_faster_Simon.frameNStart = frameN  # exact frame index
                    go_faster_Simon.tStart = t  # local t and not account for scr refresh
                    go_faster_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(go_faster_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    go_faster_Simon.status = STARTED
                    go_faster_Simon.setAutoDraw(True)
                
                # if go_faster_Simon is active this frame...
                if go_faster_Simon.status == STARTED:
                    # update params
                    pass
                
                # if go_faster_Simon is stopping this frame...
                if go_faster_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > go_faster_Simon.tStartRefresh + 1.0-frameTolerance:
                        # keep track of stop time/frame for later
                        go_faster_Simon.tStop = t  # not accounting for scr refresh
                        go_faster_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        go_faster_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        go_faster_Simon.status = FINISHED
                        go_faster_Simon.setAutoDraw(False)
                
                # *timeOut_score_Simon* updates
                
                # if timeOut_score_Simon is starting this frame...
                if timeOut_score_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    timeOut_score_Simon.frameNStart = frameN  # exact frame index
                    timeOut_score_Simon.tStart = t  # local t and not account for scr refresh
                    timeOut_score_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(timeOut_score_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    timeOut_score_Simon.status = STARTED
                    timeOut_score_Simon.setAutoDraw(True)
                
                # if timeOut_score_Simon is active this frame...
                if timeOut_score_Simon.status == STARTED:
                    # update params
                    pass
                
                # if timeOut_score_Simon is stopping this frame...
                if timeOut_score_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > timeOut_score_Simon.tStartRefresh + 1.0-frameTolerance:
                        # keep track of stop time/frame for later
                        timeOut_score_Simon.tStop = t  # not accounting for scr refresh
                        timeOut_score_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        timeOut_score_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        timeOut_score_Simon.status = FINISHED
                        timeOut_score_Simon.setAutoDraw(False)
                # Run 'Each Frame' code from prac_timer2_Simon
                if trialClock.getTime() > prac_time:
                    continueRoutine = False
                    practice_loop_Simon.finished = True
                
                # Time progress bar
                timeRemaining = 1 - (trialClock.getTime() / prac_time)
                if timeRemaining < 0:
                    timeRemaining = 0
                
                # *prac_time_remaining2_Simon* updates
                
                # if prac_time_remaining2_Simon is starting this frame...
                if prac_time_remaining2_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_time_remaining2_Simon.frameNStart = frameN  # exact frame index
                    prac_time_remaining2_Simon.tStart = t  # local t and not account for scr refresh
                    prac_time_remaining2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_time_remaining2_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_time_remaining2_Simon.status = STARTED
                    prac_time_remaining2_Simon.setAutoDraw(True)
                
                # if prac_time_remaining2_Simon is active this frame...
                if prac_time_remaining2_Simon.status == STARTED:
                    # update params
                    prac_time_remaining2_Simon.setProgress(timeRemaining, log=False)
                
                # if prac_time_remaining2_Simon is stopping this frame...
                if prac_time_remaining2_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_time_remaining2_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_time_remaining2_Simon.tStop = t  # not accounting for scr refresh
                        prac_time_remaining2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_time_remaining2_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_time_remaining2_Simon.status = FINISHED
                        prac_time_remaining2_Simon.setAutoDraw(False)
                
                # *prac_score_heading2_Simon* updates
                
                # if prac_score_heading2_Simon is starting this frame...
                if prac_score_heading2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_heading2_Simon.frameNStart = frameN  # exact frame index
                    prac_score_heading2_Simon.tStart = t  # local t and not account for scr refresh
                    prac_score_heading2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_heading2_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_heading2_Simon.status = STARTED
                    prac_score_heading2_Simon.setAutoDraw(True)
                
                # if prac_score_heading2_Simon is active this frame...
                if prac_score_heading2_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_heading2_Simon is stopping this frame...
                if prac_score_heading2_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_heading2_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_heading2_Simon.tStop = t  # not accounting for scr refresh
                        prac_score_heading2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_heading2_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_heading2_Simon.status = FINISHED
                        prac_score_heading2_Simon.setAutoDraw(False)
                
                # *prac_score_value2_Simon* updates
                
                # if prac_score_value2_Simon is starting this frame...
                if prac_score_value2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_value2_Simon.frameNStart = frameN  # exact frame index
                    prac_score_value2_Simon.tStart = t  # local t and not account for scr refresh
                    prac_score_value2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_value2_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_value2_Simon.status = STARTED
                    prac_score_value2_Simon.setAutoDraw(True)
                
                # if prac_score_value2_Simon is active this frame...
                if prac_score_value2_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_value2_Simon is stopping this frame...
                if prac_score_value2_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_value2_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_value2_Simon.tStop = t  # not accounting for scr refresh
                        prac_score_value2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_value2_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_value2_Simon.status = FINISHED
                        prac_score_value2_Simon.setAutoDraw(False)
                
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
                        currentRoutine=tooSlow_Simon,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    tooSlow_Simon.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if tooSlow_Simon.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in tooSlow_Simon.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "tooSlow_Simon" ---
            for thisComponent in tooSlow_Simon.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for tooSlow_Simon
            tooSlow_Simon.tStop = globalClock.getTime(format='float')
            tooSlow_Simon.tStopRefresh = tThisFlipGlobal
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if tooSlow_Simon.maxDurationReached:
                routineTimer.addTime(-tooSlow_Simon.maxDuration)
            elif tooSlow_Simon.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-1.000000)
            
            # --- Prepare to start Routine "prac_feedback_Simon" ---
            # create an object to store info about Routine prac_feedback_Simon
            prac_feedback_Simon = data.Routine(
                name='prac_feedback_Simon',
                components=[prac_stim1_feedback_Simon, prac_stim2_feedback_Simon, prac_resp1_feedback_Simon, prac_resp2_feedback_Simon, prac_feedback_text_Simon, prac_feedback_text2_Simon, prac_feedback1_Simon, prac_feedback2_Simon, prac_score_heading3_Simon, prac_score_value3_Simon, prac_time_remaining3_Simon],
            )
            prac_feedback_Simon.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            prac_stim1_feedback_Simon.setImage(stim)
            prac_stim2_feedback_Simon.setImage(stim2)
            prac_resp1_feedback_Simon.setImage(resp1)
            prac_resp2_feedback_Simon.setImage(resp2)
            # Run 'Begin Routine' code from prac_feedback_data_Simon
            # Determine feedback
            RESP = prac_resp_Simon.keys
            RT = prac_resp_Simon.rt
            Trial += 1
            
            if trialClock.getTime() <= prac_time and time_out == 0:
                thisExp.addData("RESP",RESP)
                thisExp.addData("RT",RT)
                thisExp.addData("Timed Out", time_out)
                if RESP == CRESP:
                    ACC = 1
                    feedback_txt = "Correct!"
                    score += 1
                    score_feedback = "Score +1"
                    correct_sound.setVolume(1)
                    correct_sound.play()
                else:
                    ACC = 0
                    feedback_txt = "Incorrect!"
                    score -= 1
                    score_feedback = "Score -1"
                    incorrect_sound.setVolume(1)
                    incorrect_sound.play()
            
            if trialClock.getTime() <= prac_time:
                thisExp.addData("Trial",Trial)
            prac_feedback_text_Simon.setText(feedback_txt)
            prac_feedback_text2_Simon.setText(score_feedback)
            prac_feedback1_Simon.setImage(feedback1)
            prac_feedback2_Simon.setImage(feedback2)
            prac_score_value3_Simon.setText(score)
            # store start times for prac_feedback_Simon
            prac_feedback_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            prac_feedback_Simon.tStart = globalClock.getTime(format='float')
            prac_feedback_Simon.status = STARTED
            prac_feedback_Simon.maxDuration = None
            # skip Routine prac_feedback_Simon if its 'Skip if' condition is True
            prac_feedback_Simon.skipped = continueRoutine and not (time_out == 1)
            continueRoutine = prac_feedback_Simon.skipped
            # keep track of which components have finished
            prac_feedback_SimonComponents = prac_feedback_Simon.components
            for thisComponent in prac_feedback_Simon.components:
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
            
            # --- Run Routine "prac_feedback_Simon" ---
            thisExp.currentRoutine = prac_feedback_Simon
            prac_feedback_Simon.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine and routineTimer.getTime() < 1.0:
                # if trial has changed, end Routine now
                if hasattr(thisPractice_loop_Simon, 'status') and thisPractice_loop_Simon.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                # Run 'Each Frame' code from prac_timer3_Simon
                if trialClock.getTime() > prac_time:
                    continueRoutine = False
                    practice_loop_Simon.finished = True
                
                # Time progress bar
                timeRemaining = 1 - (trialClock.getTime() / prac_time)
                if timeRemaining < 0:
                    timeRemaining = 0
                
                # *prac_stim1_feedback_Simon* updates
                
                # if prac_stim1_feedback_Simon is starting this frame...
                if prac_stim1_feedback_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_stim1_feedback_Simon.frameNStart = frameN  # exact frame index
                    prac_stim1_feedback_Simon.tStart = t  # local t and not account for scr refresh
                    prac_stim1_feedback_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_stim1_feedback_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_stim1_feedback_Simon.status = STARTED
                    prac_stim1_feedback_Simon.setAutoDraw(True)
                
                # if prac_stim1_feedback_Simon is active this frame...
                if prac_stim1_feedback_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_stim1_feedback_Simon is stopping this frame...
                if prac_stim1_feedback_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_stim1_feedback_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_stim1_feedback_Simon.tStop = t  # not accounting for scr refresh
                        prac_stim1_feedback_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_stim1_feedback_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_stim1_feedback_Simon.status = FINISHED
                        prac_stim1_feedback_Simon.setAutoDraw(False)
                
                # *prac_stim2_feedback_Simon* updates
                
                # if prac_stim2_feedback_Simon is starting this frame...
                if prac_stim2_feedback_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_stim2_feedback_Simon.frameNStart = frameN  # exact frame index
                    prac_stim2_feedback_Simon.tStart = t  # local t and not account for scr refresh
                    prac_stim2_feedback_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_stim2_feedback_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_stim2_feedback_Simon.status = STARTED
                    prac_stim2_feedback_Simon.setAutoDraw(True)
                
                # if prac_stim2_feedback_Simon is active this frame...
                if prac_stim2_feedback_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_stim2_feedback_Simon is stopping this frame...
                if prac_stim2_feedback_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_stim2_feedback_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_stim2_feedback_Simon.tStop = t  # not accounting for scr refresh
                        prac_stim2_feedback_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_stim2_feedback_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_stim2_feedback_Simon.status = FINISHED
                        prac_stim2_feedback_Simon.setAutoDraw(False)
                
                # *prac_resp1_feedback_Simon* updates
                
                # if prac_resp1_feedback_Simon is starting this frame...
                if prac_resp1_feedback_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp1_feedback_Simon.frameNStart = frameN  # exact frame index
                    prac_resp1_feedback_Simon.tStart = t  # local t and not account for scr refresh
                    prac_resp1_feedback_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp1_feedback_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp1_feedback_Simon.status = STARTED
                    prac_resp1_feedback_Simon.setAutoDraw(True)
                
                # if prac_resp1_feedback_Simon is active this frame...
                if prac_resp1_feedback_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_resp1_feedback_Simon is stopping this frame...
                if prac_resp1_feedback_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_resp1_feedback_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_resp1_feedback_Simon.tStop = t  # not accounting for scr refresh
                        prac_resp1_feedback_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_resp1_feedback_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_resp1_feedback_Simon.status = FINISHED
                        prac_resp1_feedback_Simon.setAutoDraw(False)
                
                # *prac_resp2_feedback_Simon* updates
                
                # if prac_resp2_feedback_Simon is starting this frame...
                if prac_resp2_feedback_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_resp2_feedback_Simon.frameNStart = frameN  # exact frame index
                    prac_resp2_feedback_Simon.tStart = t  # local t and not account for scr refresh
                    prac_resp2_feedback_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_resp2_feedback_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_resp2_feedback_Simon.status = STARTED
                    prac_resp2_feedback_Simon.setAutoDraw(True)
                
                # if prac_resp2_feedback_Simon is active this frame...
                if prac_resp2_feedback_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_resp2_feedback_Simon is stopping this frame...
                if prac_resp2_feedback_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_resp2_feedback_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_resp2_feedback_Simon.tStop = t  # not accounting for scr refresh
                        prac_resp2_feedback_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_resp2_feedback_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_resp2_feedback_Simon.status = FINISHED
                        prac_resp2_feedback_Simon.setAutoDraw(False)
                
                # *prac_feedback_text_Simon* updates
                
                # if prac_feedback_text_Simon is starting this frame...
                if prac_feedback_text_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback_text_Simon.frameNStart = frameN  # exact frame index
                    prac_feedback_text_Simon.tStart = t  # local t and not account for scr refresh
                    prac_feedback_text_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback_text_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback_text_Simon.status = STARTED
                    prac_feedback_text_Simon.setAutoDraw(True)
                
                # if prac_feedback_text_Simon is active this frame...
                if prac_feedback_text_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback_text_Simon is stopping this frame...
                if prac_feedback_text_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback_text_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback_text_Simon.tStop = t  # not accounting for scr refresh
                        prac_feedback_text_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback_text_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback_text_Simon.status = FINISHED
                        prac_feedback_text_Simon.setAutoDraw(False)
                
                # *prac_feedback_text2_Simon* updates
                
                # if prac_feedback_text2_Simon is starting this frame...
                if prac_feedback_text2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback_text2_Simon.frameNStart = frameN  # exact frame index
                    prac_feedback_text2_Simon.tStart = t  # local t and not account for scr refresh
                    prac_feedback_text2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback_text2_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback_text2_Simon.status = STARTED
                    prac_feedback_text2_Simon.setAutoDraw(True)
                
                # if prac_feedback_text2_Simon is active this frame...
                if prac_feedback_text2_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback_text2_Simon is stopping this frame...
                if prac_feedback_text2_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback_text2_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback_text2_Simon.tStop = t  # not accounting for scr refresh
                        prac_feedback_text2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback_text2_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback_text2_Simon.status = FINISHED
                        prac_feedback_text2_Simon.setAutoDraw(False)
                
                # *prac_feedback1_Simon* updates
                
                # if prac_feedback1_Simon is starting this frame...
                if prac_feedback1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback1_Simon.frameNStart = frameN  # exact frame index
                    prac_feedback1_Simon.tStart = t  # local t and not account for scr refresh
                    prac_feedback1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback1_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback1_Simon.status = STARTED
                    prac_feedback1_Simon.setAutoDraw(True)
                
                # if prac_feedback1_Simon is active this frame...
                if prac_feedback1_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback1_Simon is stopping this frame...
                if prac_feedback1_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback1_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback1_Simon.tStop = t  # not accounting for scr refresh
                        prac_feedback1_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback1_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback1_Simon.status = FINISHED
                        prac_feedback1_Simon.setAutoDraw(False)
                
                # *prac_feedback2_Simon* updates
                
                # if prac_feedback2_Simon is starting this frame...
                if prac_feedback2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_feedback2_Simon.frameNStart = frameN  # exact frame index
                    prac_feedback2_Simon.tStart = t  # local t and not account for scr refresh
                    prac_feedback2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_feedback2_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_feedback2_Simon.status = STARTED
                    prac_feedback2_Simon.setAutoDraw(True)
                
                # if prac_feedback2_Simon is active this frame...
                if prac_feedback2_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_feedback2_Simon is stopping this frame...
                if prac_feedback2_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_feedback2_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_feedback2_Simon.tStop = t  # not accounting for scr refresh
                        prac_feedback2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_feedback2_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_feedback2_Simon.status = FINISHED
                        prac_feedback2_Simon.setAutoDraw(False)
                
                # *prac_score_heading3_Simon* updates
                
                # if prac_score_heading3_Simon is starting this frame...
                if prac_score_heading3_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_heading3_Simon.frameNStart = frameN  # exact frame index
                    prac_score_heading3_Simon.tStart = t  # local t and not account for scr refresh
                    prac_score_heading3_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_heading3_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_heading3_Simon.status = STARTED
                    prac_score_heading3_Simon.setAutoDraw(True)
                
                # if prac_score_heading3_Simon is active this frame...
                if prac_score_heading3_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_heading3_Simon is stopping this frame...
                if prac_score_heading3_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_heading3_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_heading3_Simon.tStop = t  # not accounting for scr refresh
                        prac_score_heading3_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_heading3_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_heading3_Simon.status = FINISHED
                        prac_score_heading3_Simon.setAutoDraw(False)
                
                # *prac_score_value3_Simon* updates
                
                # if prac_score_value3_Simon is starting this frame...
                if prac_score_value3_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_score_value3_Simon.frameNStart = frameN  # exact frame index
                    prac_score_value3_Simon.tStart = t  # local t and not account for scr refresh
                    prac_score_value3_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_score_value3_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_score_value3_Simon.status = STARTED
                    prac_score_value3_Simon.setAutoDraw(True)
                
                # if prac_score_value3_Simon is active this frame...
                if prac_score_value3_Simon.status == STARTED:
                    # update params
                    pass
                
                # if prac_score_value3_Simon is stopping this frame...
                if prac_score_value3_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_score_value3_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_score_value3_Simon.tStop = t  # not accounting for scr refresh
                        prac_score_value3_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_score_value3_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_score_value3_Simon.status = FINISHED
                        prac_score_value3_Simon.setAutoDraw(False)
                
                # *prac_time_remaining3_Simon* updates
                
                # if prac_time_remaining3_Simon is starting this frame...
                if prac_time_remaining3_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                    # keep track of start time/frame for later
                    prac_time_remaining3_Simon.frameNStart = frameN  # exact frame index
                    prac_time_remaining3_Simon.tStart = t  # local t and not account for scr refresh
                    prac_time_remaining3_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(prac_time_remaining3_Simon, 'tStartRefresh')  # time at next scr refresh
                    # update status
                    prac_time_remaining3_Simon.status = STARTED
                    prac_time_remaining3_Simon.setAutoDraw(True)
                
                # if prac_time_remaining3_Simon is active this frame...
                if prac_time_remaining3_Simon.status == STARTED:
                    # update params
                    prac_time_remaining3_Simon.setProgress(timeRemaining, log=False)
                
                # if prac_time_remaining3_Simon is stopping this frame...
                if prac_time_remaining3_Simon.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > prac_time_remaining3_Simon.tStartRefresh + 1-frameTolerance:
                        # keep track of stop time/frame for later
                        prac_time_remaining3_Simon.tStop = t  # not accounting for scr refresh
                        prac_time_remaining3_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                        prac_time_remaining3_Simon.frameNStop = frameN  # exact frame index
                        # update status
                        prac_time_remaining3_Simon.status = FINISHED
                        prac_time_remaining3_Simon.setAutoDraw(False)
                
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
                        currentRoutine=prac_feedback_Simon,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    prac_feedback_Simon.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if prac_feedback_Simon.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in prac_feedback_Simon.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "prac_feedback_Simon" ---
            for thisComponent in prac_feedback_Simon.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for prac_feedback_Simon
            prac_feedback_Simon.tStop = globalClock.getTime(format='float')
            prac_feedback_Simon.tStopRefresh = tThisFlipGlobal
            # Run 'End Routine' code from prac_feedback_data_Simon
            #save data
            if trialClock.getTime() <= prac_time and time_out == 0:
                thisExp.addData("Score",score)
                thisExp.addData("ACC",ACC)
                thisExp.addData("PRACRIT","Prac")
                thisExp.addData("Task","Simon")
            # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
            if prac_feedback_Simon.maxDurationReached:
                routineTimer.addTime(-prac_feedback_Simon.maxDuration)
            elif prac_feedback_Simon.forceEnded:
                routineTimer.reset()
            else:
                routineTimer.addTime(-1.000000)
            # mark thisPractice_loop_Simon as finished
            if hasattr(thisPractice_loop_Simon, 'status'):
                thisPractice_loop_Simon.status = FINISHED
            # if awaiting a pause, pause now
            if practice_loop_Simon.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                practice_loop_Simon.status = STARTED
            thisExp.nextEntry()
            
        # completed 999.0 repeats of 'practice_loop_Simon'
        practice_loop_Simon.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        # --- Prepare to start Routine "pass_or_fail_Simon" ---
        # create an object to store info about Routine pass_or_fail_Simon
        pass_or_fail_Simon = data.Routine(
            name='pass_or_fail_Simon',
            components=[],
        )
        pass_or_fail_Simon.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from pass_fail_Simon
        if score >= prac_MinScore:
            pass_prac = 1
            prac_repeat_Simon.finished = True
        else:
            pass_prac = 0
        # store start times for pass_or_fail_Simon
        pass_or_fail_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        pass_or_fail_Simon.tStart = globalClock.getTime(format='float')
        pass_or_fail_Simon.status = STARTED
        pass_or_fail_Simon.maxDuration = None
        # keep track of which components have finished
        pass_or_fail_SimonComponents = pass_or_fail_Simon.components
        for thisComponent in pass_or_fail_Simon.components:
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
        
        # --- Run Routine "pass_or_fail_Simon" ---
        thisExp.currentRoutine = pass_or_fail_Simon
        pass_or_fail_Simon.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisPrac_repeat_Simon, 'status') and thisPrac_repeat_Simon.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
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
                    currentRoutine=pass_or_fail_Simon,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                pass_or_fail_Simon.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if pass_or_fail_Simon.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in pass_or_fail_Simon.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "pass_or_fail_Simon" ---
        for thisComponent in pass_or_fail_Simon.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for pass_or_fail_Simon
        pass_or_fail_Simon.tStop = globalClock.getTime(format='float')
        pass_or_fail_Simon.tStopRefresh = tThisFlipGlobal
        # the Routine "pass_or_fail_Simon" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "prac_failed_Simon" ---
        # create an object to store info about Routine prac_failed_Simon
        prac_failed_Simon = data.Routine(
            name='prac_failed_Simon',
            components=[prac_failed_instructions1_Simon, prac_failed_instructions2_Simon, prac_failed_instructions3_Simon, prac_failed_instructions4_Simon, prac_failed_stim1_Simon, prac_failed_stim2_Simon, prac_failed_resp1_Simon, prac_failed_resp2_Simon, prac_failed_feedback1_Simon, prac_failed_feedback2_Simon, prac_failed_key_Simon],
        )
        prac_failed_Simon.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from reset_prac_loop_Simon
        score = 0
        Trial = 0
        prac_failed_stim1_Simon.setImage('stim/Blank.png')
        prac_failed_stim2_Simon.setImage('stim/Left_Arrow.png')
        # create starting attributes for prac_failed_key_Simon
        prac_failed_key_Simon.keys = []
        prac_failed_key_Simon.rt = []
        _prac_failed_key_Simon_allKeys = []
        # store start times for prac_failed_Simon
        prac_failed_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        prac_failed_Simon.tStart = globalClock.getTime(format='float')
        prac_failed_Simon.status = STARTED
        prac_failed_Simon.maxDuration = None
        # skip Routine prac_failed_Simon if its 'Skip if' condition is True
        prac_failed_Simon.skipped = continueRoutine and not (pass_prac == 1)
        continueRoutine = prac_failed_Simon.skipped
        # keep track of which components have finished
        prac_failed_SimonComponents = prac_failed_Simon.components
        for thisComponent in prac_failed_Simon.components:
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
        
        # --- Run Routine "prac_failed_Simon" ---
        thisExp.currentRoutine = prac_failed_Simon
        prac_failed_Simon.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisPrac_repeat_Simon, 'status') and thisPrac_repeat_Simon.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *prac_failed_instructions1_Simon* updates
            
            # if prac_failed_instructions1_Simon is starting this frame...
            if prac_failed_instructions1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions1_Simon.frameNStart = frameN  # exact frame index
                prac_failed_instructions1_Simon.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions1_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions1_Simon.status = STARTED
                prac_failed_instructions1_Simon.setAutoDraw(True)
            
            # if prac_failed_instructions1_Simon is active this frame...
            if prac_failed_instructions1_Simon.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions2_Simon* updates
            
            # if prac_failed_instructions2_Simon is starting this frame...
            if prac_failed_instructions2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions2_Simon.frameNStart = frameN  # exact frame index
                prac_failed_instructions2_Simon.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions2_Simon.status = STARTED
                prac_failed_instructions2_Simon.setAutoDraw(True)
            
            # if prac_failed_instructions2_Simon is active this frame...
            if prac_failed_instructions2_Simon.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions3_Simon* updates
            
            # if prac_failed_instructions3_Simon is starting this frame...
            if prac_failed_instructions3_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions3_Simon.frameNStart = frameN  # exact frame index
                prac_failed_instructions3_Simon.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions3_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions3_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions3_Simon.status = STARTED
                prac_failed_instructions3_Simon.setAutoDraw(True)
            
            # if prac_failed_instructions3_Simon is active this frame...
            if prac_failed_instructions3_Simon.status == STARTED:
                # update params
                pass
            
            # *prac_failed_instructions4_Simon* updates
            
            # if prac_failed_instructions4_Simon is starting this frame...
            if prac_failed_instructions4_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_instructions4_Simon.frameNStart = frameN  # exact frame index
                prac_failed_instructions4_Simon.tStart = t  # local t and not account for scr refresh
                prac_failed_instructions4_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_instructions4_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_instructions4_Simon.status = STARTED
                prac_failed_instructions4_Simon.setAutoDraw(True)
            
            # if prac_failed_instructions4_Simon is active this frame...
            if prac_failed_instructions4_Simon.status == STARTED:
                # update params
                pass
            
            # *prac_failed_stim1_Simon* updates
            
            # if prac_failed_stim1_Simon is starting this frame...
            if prac_failed_stim1_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_stim1_Simon.frameNStart = frameN  # exact frame index
                prac_failed_stim1_Simon.tStart = t  # local t and not account for scr refresh
                prac_failed_stim1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_stim1_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_stim1_Simon.status = STARTED
                prac_failed_stim1_Simon.setAutoDraw(True)
            
            # if prac_failed_stim1_Simon is active this frame...
            if prac_failed_stim1_Simon.status == STARTED:
                # update params
                pass
            
            # *prac_failed_stim2_Simon* updates
            
            # if prac_failed_stim2_Simon is starting this frame...
            if prac_failed_stim2_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_stim2_Simon.frameNStart = frameN  # exact frame index
                prac_failed_stim2_Simon.tStart = t  # local t and not account for scr refresh
                prac_failed_stim2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_stim2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_stim2_Simon.status = STARTED
                prac_failed_stim2_Simon.setAutoDraw(True)
            
            # if prac_failed_stim2_Simon is active this frame...
            if prac_failed_stim2_Simon.status == STARTED:
                # update params
                pass
            
            # *prac_failed_resp1_Simon* updates
            
            # if prac_failed_resp1_Simon is starting this frame...
            if prac_failed_resp1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_resp1_Simon.frameNStart = frameN  # exact frame index
                prac_failed_resp1_Simon.tStart = t  # local t and not account for scr refresh
                prac_failed_resp1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_resp1_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_resp1_Simon.status = STARTED
                prac_failed_resp1_Simon.setAutoDraw(True)
            
            # if prac_failed_resp1_Simon is active this frame...
            if prac_failed_resp1_Simon.status == STARTED:
                # update params
                pass
            
            # *prac_failed_resp2_Simon* updates
            
            # if prac_failed_resp2_Simon is starting this frame...
            if prac_failed_resp2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_resp2_Simon.frameNStart = frameN  # exact frame index
                prac_failed_resp2_Simon.tStart = t  # local t and not account for scr refresh
                prac_failed_resp2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_resp2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_resp2_Simon.status = STARTED
                prac_failed_resp2_Simon.setAutoDraw(True)
            
            # if prac_failed_resp2_Simon is active this frame...
            if prac_failed_resp2_Simon.status == STARTED:
                # update params
                pass
            
            # *prac_failed_feedback1_Simon* updates
            
            # if prac_failed_feedback1_Simon is starting this frame...
            if prac_failed_feedback1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_feedback1_Simon.frameNStart = frameN  # exact frame index
                prac_failed_feedback1_Simon.tStart = t  # local t and not account for scr refresh
                prac_failed_feedback1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_feedback1_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_feedback1_Simon.status = STARTED
                prac_failed_feedback1_Simon.setAutoDraw(True)
            
            # if prac_failed_feedback1_Simon is active this frame...
            if prac_failed_feedback1_Simon.status == STARTED:
                # update params
                pass
            
            # *prac_failed_feedback2_Simon* updates
            
            # if prac_failed_feedback2_Simon is starting this frame...
            if prac_failed_feedback2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_feedback2_Simon.frameNStart = frameN  # exact frame index
                prac_failed_feedback2_Simon.tStart = t  # local t and not account for scr refresh
                prac_failed_feedback2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_feedback2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_feedback2_Simon.status = STARTED
                prac_failed_feedback2_Simon.setAutoDraw(True)
            
            # if prac_failed_feedback2_Simon is active this frame...
            if prac_failed_feedback2_Simon.status == STARTED:
                # update params
                pass
            
            # *prac_failed_key_Simon* updates
            
            # if prac_failed_key_Simon is starting this frame...
            if prac_failed_key_Simon.status == NOT_STARTED and t >= 3-frameTolerance:
                # keep track of start time/frame for later
                prac_failed_key_Simon.frameNStart = frameN  # exact frame index
                prac_failed_key_Simon.tStart = t  # local t and not account for scr refresh
                prac_failed_key_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(prac_failed_key_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                prac_failed_key_Simon.status = STARTED
                # keyboard checking is just starting
                prac_failed_key_Simon.clock.reset()  # now t=0
            if prac_failed_key_Simon.status == STARTED:
                theseKeys = prac_failed_key_Simon.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _prac_failed_key_Simon_allKeys.extend(theseKeys)
                if len(_prac_failed_key_Simon_allKeys):
                    prac_failed_key_Simon.keys = _prac_failed_key_Simon_allKeys[-1].name  # just the last key pressed
                    prac_failed_key_Simon.rt = _prac_failed_key_Simon_allKeys[-1].rt
                    prac_failed_key_Simon.duration = _prac_failed_key_Simon_allKeys[-1].duration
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
                    currentRoutine=prac_failed_Simon,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                prac_failed_Simon.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if prac_failed_Simon.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in prac_failed_Simon.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "prac_failed_Simon" ---
        for thisComponent in prac_failed_Simon.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for prac_failed_Simon
        prac_failed_Simon.tStop = globalClock.getTime(format='float')
        prac_failed_Simon.tStopRefresh = tThisFlipGlobal
        # the Routine "prac_failed_Simon" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        # mark thisPrac_repeat_Simon as finished
        if hasattr(thisPrac_repeat_Simon, 'status'):
            thisPrac_repeat_Simon.status = FINISHED
        # if awaiting a pause, pause now
        if prac_repeat_Simon.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            prac_repeat_Simon.status = STARTED
        thisExp.nextEntry()
        
    # completed 999.0 repeats of 'prac_repeat_Simon'
    prac_repeat_Simon.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "prac_passed_Simon" ---
    # create an object to store info about Routine prac_passed_Simon
    prac_passed_Simon = data.Routine(
        name='prac_passed_Simon',
        components=[crit_instructions1_Simon, crit_instructions2_Simon, crit_instructions3_Simon, crit_instructions4_Simon, crit_example_stim1_Simon, crit_example_stim2_Simon, crit_example_resp1_Simon, crit_example_resp2_Simon, crit_example_feedback1_Simon, crit_example_feedback2_Simon, begin_crit_Simon],
    )
    prac_passed_Simon.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    crit_example_stim1_Simon.setImage('stim/Right_Arrow.png')
    crit_example_stim2_Simon.setImage('stim/Blank.png')
    # Run 'Begin Routine' code from reset_score_Simon
    score = 0
    Trial = 0
    # create starting attributes for begin_crit_Simon
    begin_crit_Simon.keys = []
    begin_crit_Simon.rt = []
    _begin_crit_Simon_allKeys = []
    # store start times for prac_passed_Simon
    prac_passed_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    prac_passed_Simon.tStart = globalClock.getTime(format='float')
    prac_passed_Simon.status = STARTED
    prac_passed_Simon.maxDuration = None
    # keep track of which components have finished
    prac_passed_SimonComponents = prac_passed_Simon.components
    for thisComponent in prac_passed_Simon.components:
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
    
    # --- Run Routine "prac_passed_Simon" ---
    thisExp.currentRoutine = prac_passed_Simon
    prac_passed_Simon.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *crit_instructions1_Simon* updates
        
        # if crit_instructions1_Simon is starting this frame...
        if crit_instructions1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions1_Simon.frameNStart = frameN  # exact frame index
            crit_instructions1_Simon.tStart = t  # local t and not account for scr refresh
            crit_instructions1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions1_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions1_Simon.status = STARTED
            crit_instructions1_Simon.setAutoDraw(True)
        
        # if crit_instructions1_Simon is active this frame...
        if crit_instructions1_Simon.status == STARTED:
            # update params
            pass
        
        # *crit_instructions2_Simon* updates
        
        # if crit_instructions2_Simon is starting this frame...
        if crit_instructions2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions2_Simon.frameNStart = frameN  # exact frame index
            crit_instructions2_Simon.tStart = t  # local t and not account for scr refresh
            crit_instructions2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions2_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions2_Simon.status = STARTED
            crit_instructions2_Simon.setAutoDraw(True)
        
        # if crit_instructions2_Simon is active this frame...
        if crit_instructions2_Simon.status == STARTED:
            # update params
            pass
        
        # *crit_instructions3_Simon* updates
        
        # if crit_instructions3_Simon is starting this frame...
        if crit_instructions3_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions3_Simon.frameNStart = frameN  # exact frame index
            crit_instructions3_Simon.tStart = t  # local t and not account for scr refresh
            crit_instructions3_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions3_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions3_Simon.status = STARTED
            crit_instructions3_Simon.setAutoDraw(True)
        
        # if crit_instructions3_Simon is active this frame...
        if crit_instructions3_Simon.status == STARTED:
            # update params
            pass
        
        # *crit_instructions4_Simon* updates
        
        # if crit_instructions4_Simon is starting this frame...
        if crit_instructions4_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_instructions4_Simon.frameNStart = frameN  # exact frame index
            crit_instructions4_Simon.tStart = t  # local t and not account for scr refresh
            crit_instructions4_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_instructions4_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_instructions4_Simon.status = STARTED
            crit_instructions4_Simon.setAutoDraw(True)
        
        # if crit_instructions4_Simon is active this frame...
        if crit_instructions4_Simon.status == STARTED:
            # update params
            pass
        
        # *crit_example_stim1_Simon* updates
        
        # if crit_example_stim1_Simon is starting this frame...
        if crit_example_stim1_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_stim1_Simon.frameNStart = frameN  # exact frame index
            crit_example_stim1_Simon.tStart = t  # local t and not account for scr refresh
            crit_example_stim1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_stim1_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_stim1_Simon.status = STARTED
            crit_example_stim1_Simon.setAutoDraw(True)
        
        # if crit_example_stim1_Simon is active this frame...
        if crit_example_stim1_Simon.status == STARTED:
            # update params
            pass
        
        # *crit_example_stim2_Simon* updates
        
        # if crit_example_stim2_Simon is starting this frame...
        if crit_example_stim2_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_stim2_Simon.frameNStart = frameN  # exact frame index
            crit_example_stim2_Simon.tStart = t  # local t and not account for scr refresh
            crit_example_stim2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_stim2_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_stim2_Simon.status = STARTED
            crit_example_stim2_Simon.setAutoDraw(True)
        
        # if crit_example_stim2_Simon is active this frame...
        if crit_example_stim2_Simon.status == STARTED:
            # update params
            pass
        
        # *crit_example_resp1_Simon* updates
        
        # if crit_example_resp1_Simon is starting this frame...
        if crit_example_resp1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_resp1_Simon.frameNStart = frameN  # exact frame index
            crit_example_resp1_Simon.tStart = t  # local t and not account for scr refresh
            crit_example_resp1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_resp1_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_resp1_Simon.status = STARTED
            crit_example_resp1_Simon.setAutoDraw(True)
        
        # if crit_example_resp1_Simon is active this frame...
        if crit_example_resp1_Simon.status == STARTED:
            # update params
            pass
        
        # *crit_example_resp2_Simon* updates
        
        # if crit_example_resp2_Simon is starting this frame...
        if crit_example_resp2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_resp2_Simon.frameNStart = frameN  # exact frame index
            crit_example_resp2_Simon.tStart = t  # local t and not account for scr refresh
            crit_example_resp2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_resp2_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_resp2_Simon.status = STARTED
            crit_example_resp2_Simon.setAutoDraw(True)
        
        # if crit_example_resp2_Simon is active this frame...
        if crit_example_resp2_Simon.status == STARTED:
            # update params
            pass
        
        # *crit_example_feedback1_Simon* updates
        
        # if crit_example_feedback1_Simon is starting this frame...
        if crit_example_feedback1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_feedback1_Simon.frameNStart = frameN  # exact frame index
            crit_example_feedback1_Simon.tStart = t  # local t and not account for scr refresh
            crit_example_feedback1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_feedback1_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_feedback1_Simon.status = STARTED
            crit_example_feedback1_Simon.setAutoDraw(True)
        
        # if crit_example_feedback1_Simon is active this frame...
        if crit_example_feedback1_Simon.status == STARTED:
            # update params
            pass
        
        # *crit_example_feedback2_Simon* updates
        
        # if crit_example_feedback2_Simon is starting this frame...
        if crit_example_feedback2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            crit_example_feedback2_Simon.frameNStart = frameN  # exact frame index
            crit_example_feedback2_Simon.tStart = t  # local t and not account for scr refresh
            crit_example_feedback2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(crit_example_feedback2_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            crit_example_feedback2_Simon.status = STARTED
            crit_example_feedback2_Simon.setAutoDraw(True)
        
        # if crit_example_feedback2_Simon is active this frame...
        if crit_example_feedback2_Simon.status == STARTED:
            # update params
            pass
        
        # *begin_crit_Simon* updates
        
        # if begin_crit_Simon is starting this frame...
        if begin_crit_Simon.status == NOT_STARTED and t >= 3-frameTolerance:
            # keep track of start time/frame for later
            begin_crit_Simon.frameNStart = frameN  # exact frame index
            begin_crit_Simon.tStart = t  # local t and not account for scr refresh
            begin_crit_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(begin_crit_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            begin_crit_Simon.status = STARTED
            # keyboard checking is just starting
            begin_crit_Simon.clock.reset()  # now t=0
        if begin_crit_Simon.status == STARTED:
            theseKeys = begin_crit_Simon.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
            _begin_crit_Simon_allKeys.extend(theseKeys)
            if len(_begin_crit_Simon_allKeys):
                begin_crit_Simon.keys = _begin_crit_Simon_allKeys[-1].name  # just the last key pressed
                begin_crit_Simon.rt = _begin_crit_Simon_allKeys[-1].rt
                begin_crit_Simon.duration = _begin_crit_Simon_allKeys[-1].duration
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
                currentRoutine=prac_passed_Simon,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            prac_passed_Simon.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if prac_passed_Simon.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in prac_passed_Simon.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "prac_passed_Simon" ---
    for thisComponent in prac_passed_Simon.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for prac_passed_Simon
    prac_passed_Simon.tStop = globalClock.getTime(format='float')
    prac_passed_Simon.tStopRefresh = tThisFlipGlobal
    thisExp.nextEntry()
    # the Routine "prac_passed_Simon" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset()
    
    # --- Prepare to start Routine "crit_countdown_Simon" ---
    # create an object to store info about Routine crit_countdown_Simon
    crit_countdown_Simon = data.Routine(
        name='crit_countdown_Simon',
        components=[critCount3_Simon, critCount2_Simon, critCount1_Simon, critCount_heading_Simon],
    )
    crit_countdown_Simon.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # store start times for crit_countdown_Simon
    crit_countdown_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    crit_countdown_Simon.tStart = globalClock.getTime(format='float')
    crit_countdown_Simon.status = STARTED
    crit_countdown_Simon.maxDuration = None
    # keep track of which components have finished
    crit_countdown_SimonComponents = crit_countdown_Simon.components
    for thisComponent in crit_countdown_Simon.components:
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
    
    # --- Run Routine "crit_countdown_Simon" ---
    thisExp.currentRoutine = crit_countdown_Simon
    crit_countdown_Simon.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine and routineTimer.getTime() < 3.0:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        
        # *critCount3_Simon* updates
        
        # if critCount3_Simon is starting this frame...
        if critCount3_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            critCount3_Simon.frameNStart = frameN  # exact frame index
            critCount3_Simon.tStart = t  # local t and not account for scr refresh
            critCount3_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount3_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount3_Simon.status = STARTED
            critCount3_Simon.setAutoDraw(True)
        
        # if critCount3_Simon is active this frame...
        if critCount3_Simon.status == STARTED:
            # update params
            pass
        
        # if critCount3_Simon is stopping this frame...
        if critCount3_Simon.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount3_Simon.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                critCount3_Simon.tStop = t  # not accounting for scr refresh
                critCount3_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                critCount3_Simon.frameNStop = frameN  # exact frame index
                # update status
                critCount3_Simon.status = FINISHED
                critCount3_Simon.setAutoDraw(False)
        
        # *critCount2_Simon* updates
        
        # if critCount2_Simon is starting this frame...
        if critCount2_Simon.status == NOT_STARTED and t >= 1.0-frameTolerance:
            # keep track of start time/frame for later
            critCount2_Simon.frameNStart = frameN  # exact frame index
            critCount2_Simon.tStart = t  # local t and not account for scr refresh
            critCount2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount2_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount2_Simon.status = STARTED
            critCount2_Simon.setAutoDraw(True)
        
        # if critCount2_Simon is active this frame...
        if critCount2_Simon.status == STARTED:
            # update params
            pass
        
        # if critCount2_Simon is stopping this frame...
        if critCount2_Simon.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount2_Simon.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                critCount2_Simon.tStop = t  # not accounting for scr refresh
                critCount2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                critCount2_Simon.frameNStop = frameN  # exact frame index
                # update status
                critCount2_Simon.status = FINISHED
                critCount2_Simon.setAutoDraw(False)
        
        # *critCount1_Simon* updates
        
        # if critCount1_Simon is starting this frame...
        if critCount1_Simon.status == NOT_STARTED and t >= 2-frameTolerance:
            # keep track of start time/frame for later
            critCount1_Simon.frameNStart = frameN  # exact frame index
            critCount1_Simon.tStart = t  # local t and not account for scr refresh
            critCount1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount1_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount1_Simon.status = STARTED
            critCount1_Simon.setAutoDraw(True)
        
        # if critCount1_Simon is active this frame...
        if critCount1_Simon.status == STARTED:
            # update params
            pass
        
        # if critCount1_Simon is stopping this frame...
        if critCount1_Simon.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount1_Simon.tStartRefresh + 1.0-frameTolerance:
                # keep track of stop time/frame for later
                critCount1_Simon.tStop = t  # not accounting for scr refresh
                critCount1_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                critCount1_Simon.frameNStop = frameN  # exact frame index
                # update status
                critCount1_Simon.status = FINISHED
                critCount1_Simon.setAutoDraw(False)
        
        # *critCount_heading_Simon* updates
        
        # if critCount_heading_Simon is starting this frame...
        if critCount_heading_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            critCount_heading_Simon.frameNStart = frameN  # exact frame index
            critCount_heading_Simon.tStart = t  # local t and not account for scr refresh
            critCount_heading_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(critCount_heading_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            critCount_heading_Simon.status = STARTED
            critCount_heading_Simon.setAutoDraw(True)
        
        # if critCount_heading_Simon is active this frame...
        if critCount_heading_Simon.status == STARTED:
            # update params
            pass
        
        # if critCount_heading_Simon is stopping this frame...
        if critCount_heading_Simon.status == STARTED:
            # is it time to stop? (based on global clock, using actual start)
            if tThisFlipGlobal > critCount_heading_Simon.tStartRefresh + 3-frameTolerance:
                # keep track of stop time/frame for later
                critCount_heading_Simon.tStop = t  # not accounting for scr refresh
                critCount_heading_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                critCount_heading_Simon.frameNStop = frameN  # exact frame index
                # update status
                critCount_heading_Simon.status = FINISHED
                critCount_heading_Simon.setAutoDraw(False)
        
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
                currentRoutine=crit_countdown_Simon,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            crit_countdown_Simon.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if crit_countdown_Simon.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in crit_countdown_Simon.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "crit_countdown_Simon" ---
    for thisComponent in crit_countdown_Simon.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for crit_countdown_Simon
    crit_countdown_Simon.tStop = globalClock.getTime(format='float')
    crit_countdown_Simon.tStopRefresh = tThisFlipGlobal
    # Run 'End Routine' code from trialClock_Simon2
    trialClock.reset()
    # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
    if crit_countdown_Simon.maxDurationReached:
        routineTimer.addTime(-crit_countdown_Simon.maxDuration)
    elif crit_countdown_Simon.forceEnded:
        routineTimer.reset()
    else:
        routineTimer.addTime(-3.000000)
    thisExp.nextEntry()
    
    # set up handler to look after randomisation of conditions etc
    critical_loop_Simon = data.TrialHandler2(
        name='critical_loop_Simon',
        nReps=999, 
        method='random', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=data.importConditions('stim/stim_sheet_Simon.xlsx'), 
        seed=None, 
        isTrials=True, 
    )
    thisExp.addLoop(critical_loop_Simon)  # add the loop to the experiment
    thisCritical_loop_Simon = critical_loop_Simon.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisCritical_loop_Simon.rgb)
    if thisCritical_loop_Simon != None:
        for paramName in thisCritical_loop_Simon:
            globals()[paramName] = thisCritical_loop_Simon[paramName]
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    for thisCritical_loop_Simon in critical_loop_Simon:
        critical_loop_Simon.status = STARTED
        if hasattr(thisCritical_loop_Simon, 'status'):
            thisCritical_loop_Simon.status = STARTED
        currentLoop = critical_loop_Simon
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # abbreviate parameter names if possible (e.g. rgb = thisCritical_loop_Simon.rgb)
        if thisCritical_loop_Simon != None:
            for paramName in thisCritical_loop_Simon:
                globals()[paramName] = thisCritical_loop_Simon[paramName]
        
        # --- Prepare to start Routine "crit_trials_Simon" ---
        # create an object to store info about Routine crit_trials_Simon
        crit_trials_Simon = data.Routine(
            name='crit_trials_Simon',
            components=[crit_stim1_Simon, crit_stim2_Simon, crit_resp1_Simon, crit_resp2_Simon, crit_resp_Simon, crit_score_heading_Simon, crit_score_value_Simon, crit_time_remaining1_Simon],
        )
        crit_trials_Simon.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        crit_stim1_Simon.setImage(stim)
        crit_stim2_Simon.setImage(stim2)
        crit_resp1_Simon.setImage(resp1)
        crit_resp2_Simon.setImage(resp2)
        # create starting attributes for crit_resp_Simon
        crit_resp_Simon.keys = []
        crit_resp_Simon.rt = []
        _crit_resp_Simon_allKeys = []
        crit_score_value_Simon.setText(score)
        # store start times for crit_trials_Simon
        crit_trials_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        crit_trials_Simon.tStart = globalClock.getTime(format='float')
        crit_trials_Simon.status = STARTED
        crit_trials_Simon.maxDuration = None
        # keep track of which components have finished
        crit_trials_SimonComponents = crit_trials_Simon.components
        for thisComponent in crit_trials_Simon.components:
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
        
        # --- Run Routine "crit_trials_Simon" ---
        thisExp.currentRoutine = crit_trials_Simon
        crit_trials_Simon.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisCritical_loop_Simon, 'status') and thisCritical_loop_Simon.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from crit_timer_Simon
            if trialClock.getTime() > crit_time:
                continueRoutine = False
                critical_loop_Simon.finished = True
            
            # Time progress bar
            timeRemaining = 1 - (trialClock.getTime() / crit_time)
            if timeRemaining < 0:
                timeRemaining = 0
            
            # *crit_stim1_Simon* updates
            
            # if crit_stim1_Simon is starting this frame...
            if crit_stim1_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                crit_stim1_Simon.frameNStart = frameN  # exact frame index
                crit_stim1_Simon.tStart = t  # local t and not account for scr refresh
                crit_stim1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_stim1_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_stim1_Simon.status = STARTED
                crit_stim1_Simon.setAutoDraw(True)
            
            # if crit_stim1_Simon is active this frame...
            if crit_stim1_Simon.status == STARTED:
                # update params
                pass
            
            # *crit_stim2_Simon* updates
            
            # if crit_stim2_Simon is starting this frame...
            if crit_stim2_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                crit_stim2_Simon.frameNStart = frameN  # exact frame index
                crit_stim2_Simon.tStart = t  # local t and not account for scr refresh
                crit_stim2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_stim2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_stim2_Simon.status = STARTED
                crit_stim2_Simon.setAutoDraw(True)
            
            # if crit_stim2_Simon is active this frame...
            if crit_stim2_Simon.status == STARTED:
                # update params
                pass
            
            # *crit_resp1_Simon* updates
            
            # if crit_resp1_Simon is starting this frame...
            if crit_resp1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp1_Simon.frameNStart = frameN  # exact frame index
                crit_resp1_Simon.tStart = t  # local t and not account for scr refresh
                crit_resp1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp1_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp1_Simon.status = STARTED
                crit_resp1_Simon.setAutoDraw(True)
            
            # if crit_resp1_Simon is active this frame...
            if crit_resp1_Simon.status == STARTED:
                # update params
                pass
            
            # *crit_resp2_Simon* updates
            
            # if crit_resp2_Simon is starting this frame...
            if crit_resp2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp2_Simon.frameNStart = frameN  # exact frame index
                crit_resp2_Simon.tStart = t  # local t and not account for scr refresh
                crit_resp2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp2_Simon.status = STARTED
                crit_resp2_Simon.setAutoDraw(True)
            
            # if crit_resp2_Simon is active this frame...
            if crit_resp2_Simon.status == STARTED:
                # update params
                pass
            
            # *crit_resp_Simon* updates
            
            # if crit_resp_Simon is starting this frame...
            if crit_resp_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp_Simon.frameNStart = frameN  # exact frame index
                crit_resp_Simon.tStart = t  # local t and not account for scr refresh
                crit_resp_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp_Simon.status = STARTED
                # keyboard checking is just starting
                crit_resp_Simon.clock.reset()  # now t=0
            if crit_resp_Simon.status == STARTED:
                theseKeys = crit_resp_Simon.getKeys(keyList=['q','p'], ignoreKeys=["escape"], waitRelease=False)
                _crit_resp_Simon_allKeys.extend(theseKeys)
                if len(_crit_resp_Simon_allKeys):
                    crit_resp_Simon.keys = _crit_resp_Simon_allKeys[-1].name  # just the last key pressed
                    crit_resp_Simon.rt = _crit_resp_Simon_allKeys[-1].rt
                    crit_resp_Simon.duration = _crit_resp_Simon_allKeys[-1].duration
                    # a response ends the routine
                    continueRoutine = False
            
            # *crit_score_heading_Simon* updates
            
            # if crit_score_heading_Simon is starting this frame...
            if crit_score_heading_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_heading_Simon.frameNStart = frameN  # exact frame index
                crit_score_heading_Simon.tStart = t  # local t and not account for scr refresh
                crit_score_heading_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_heading_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_heading_Simon.status = STARTED
                crit_score_heading_Simon.setAutoDraw(True)
            
            # if crit_score_heading_Simon is active this frame...
            if crit_score_heading_Simon.status == STARTED:
                # update params
                pass
            
            # *crit_score_value_Simon* updates
            
            # if crit_score_value_Simon is starting this frame...
            if crit_score_value_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_value_Simon.frameNStart = frameN  # exact frame index
                crit_score_value_Simon.tStart = t  # local t and not account for scr refresh
                crit_score_value_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_value_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_value_Simon.status = STARTED
                crit_score_value_Simon.setAutoDraw(True)
            
            # if crit_score_value_Simon is active this frame...
            if crit_score_value_Simon.status == STARTED:
                # update params
                pass
            
            # *crit_time_remaining1_Simon* updates
            
            # if crit_time_remaining1_Simon is starting this frame...
            if crit_time_remaining1_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                crit_time_remaining1_Simon.frameNStart = frameN  # exact frame index
                crit_time_remaining1_Simon.tStart = t  # local t and not account for scr refresh
                crit_time_remaining1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_time_remaining1_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_time_remaining1_Simon.status = STARTED
                crit_time_remaining1_Simon.setAutoDraw(True)
            
            # if crit_time_remaining1_Simon is active this frame...
            if crit_time_remaining1_Simon.status == STARTED:
                # update params
                crit_time_remaining1_Simon.setProgress(timeRemaining, log=False)
            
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
                    currentRoutine=crit_trials_Simon,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                crit_trials_Simon.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if crit_trials_Simon.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in crit_trials_Simon.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "crit_trials_Simon" ---
        for thisComponent in crit_trials_Simon.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for crit_trials_Simon
        crit_trials_Simon.tStop = globalClock.getTime(format='float')
        crit_trials_Simon.tStopRefresh = tThisFlipGlobal
        # the Routine "crit_trials_Simon" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "crit_feedback_Simon" ---
        # create an object to store info about Routine crit_feedback_Simon
        crit_feedback_Simon = data.Routine(
            name='crit_feedback_Simon',
            components=[crit_stim1_feedback_Simon, crit_stim2_feedback_Simon, crit_resp1_feedback_Simon, crit_resp2_feedback_Simon, crit_feedback_text_Simon, crit_feedback_text2_Simon, crit_feedback1_Simon, crit_feedback2_Simon, crit_score_heading2_Simon, crit_score_value2_Simon, crit_time_remaining2_Simon],
        )
        crit_feedback_Simon.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        crit_stim1_feedback_Simon.setImage(stim)
        crit_stim2_feedback_Simon.setImage(stim2)
        crit_resp1_feedback_Simon.setImage(resp1)
        crit_resp2_feedback_Simon.setImage(resp2)
        # Run 'Begin Routine' code from crit_feedback_data_Simon
        # Determine feedback
        RESP = crit_resp_Simon.keys
        RT = crit_resp_Simon.rt
        Trial += 1
        
        if trialClock.getTime() <= crit_time:
            if RESP == CRESP: # Set correct values
                ACC = 1
                feedback_txt = "Correct!"
                score += 1
                score_feedback = "Score +1"
                correct_sound.setVolume(1)
                correct_sound.play()
            else: # Set incorrect values
                ACC = 0
                feedback_txt = "Incorrect!"
                score -= 1
                score_feedback = "Score -1"
                incorrect_sound.setVolume(1)
                incorrect_sound.play()
        
        # Save data
        if trialClock.getTime() <= crit_time:
            thisExp.addData("Trial",Trial)
            thisExp.addData("RESP",RESP)
            thisExp.addData("RT",RT)
            thisExp.addData("Score",score)
            thisExp.addData("ACC",ACC)
            thisExp.addData("PRACRIT","Crit")
            thisExp.addData("Task","Simon")
        crit_feedback_text_Simon.setText(feedback_txt)
        crit_feedback_text2_Simon.setText(score_feedback)
        crit_feedback1_Simon.setImage(feedback1)
        crit_feedback2_Simon.setImage(feedback2)
        crit_score_value2_Simon.setText(score)
        # store start times for crit_feedback_Simon
        crit_feedback_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        crit_feedback_Simon.tStart = globalClock.getTime(format='float')
        crit_feedback_Simon.status = STARTED
        crit_feedback_Simon.maxDuration = None
        # keep track of which components have finished
        crit_feedback_SimonComponents = crit_feedback_Simon.components
        for thisComponent in crit_feedback_Simon.components:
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
        
        # --- Run Routine "crit_feedback_Simon" ---
        thisExp.currentRoutine = crit_feedback_Simon
        crit_feedback_Simon.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine and routineTimer.getTime() < 1.0:
            # if trial has changed, end Routine now
            if hasattr(thisCritical_loop_Simon, 'status') and thisCritical_loop_Simon.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            # Run 'Each Frame' code from crit_timer2_Simon
            if trialClock.getTime() > crit_time:
                continueRoutine = False  # stops current routine
                critical_loop_Simon.finished = True   # ends the loop
            
            # Time progress bar
            timeRemaining = 1 - (trialClock.getTime() / crit_time)
            if timeRemaining < 0:
                timeRemaining = 0
            
            # *crit_stim1_feedback_Simon* updates
            
            # if crit_stim1_feedback_Simon is starting this frame...
            if crit_stim1_feedback_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                crit_stim1_feedback_Simon.frameNStart = frameN  # exact frame index
                crit_stim1_feedback_Simon.tStart = t  # local t and not account for scr refresh
                crit_stim1_feedback_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_stim1_feedback_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_stim1_feedback_Simon.status = STARTED
                crit_stim1_feedback_Simon.setAutoDraw(True)
            
            # if crit_stim1_feedback_Simon is active this frame...
            if crit_stim1_feedback_Simon.status == STARTED:
                # update params
                pass
            
            # if crit_stim1_feedback_Simon is stopping this frame...
            if crit_stim1_feedback_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_stim1_feedback_Simon.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_stim1_feedback_Simon.tStop = t  # not accounting for scr refresh
                    crit_stim1_feedback_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_stim1_feedback_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    crit_stim1_feedback_Simon.status = FINISHED
                    crit_stim1_feedback_Simon.setAutoDraw(False)
            
            # *crit_stim2_feedback_Simon* updates
            
            # if crit_stim2_feedback_Simon is starting this frame...
            if crit_stim2_feedback_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                crit_stim2_feedback_Simon.frameNStart = frameN  # exact frame index
                crit_stim2_feedback_Simon.tStart = t  # local t and not account for scr refresh
                crit_stim2_feedback_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_stim2_feedback_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_stim2_feedback_Simon.status = STARTED
                crit_stim2_feedback_Simon.setAutoDraw(True)
            
            # if crit_stim2_feedback_Simon is active this frame...
            if crit_stim2_feedback_Simon.status == STARTED:
                # update params
                pass
            
            # if crit_stim2_feedback_Simon is stopping this frame...
            if crit_stim2_feedback_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_stim2_feedback_Simon.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_stim2_feedback_Simon.tStop = t  # not accounting for scr refresh
                    crit_stim2_feedback_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_stim2_feedback_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    crit_stim2_feedback_Simon.status = FINISHED
                    crit_stim2_feedback_Simon.setAutoDraw(False)
            
            # *crit_resp1_feedback_Simon* updates
            
            # if crit_resp1_feedback_Simon is starting this frame...
            if crit_resp1_feedback_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp1_feedback_Simon.frameNStart = frameN  # exact frame index
                crit_resp1_feedback_Simon.tStart = t  # local t and not account for scr refresh
                crit_resp1_feedback_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp1_feedback_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp1_feedback_Simon.status = STARTED
                crit_resp1_feedback_Simon.setAutoDraw(True)
            
            # if crit_resp1_feedback_Simon is active this frame...
            if crit_resp1_feedback_Simon.status == STARTED:
                # update params
                pass
            
            # if crit_resp1_feedback_Simon is stopping this frame...
            if crit_resp1_feedback_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_resp1_feedback_Simon.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_resp1_feedback_Simon.tStop = t  # not accounting for scr refresh
                    crit_resp1_feedback_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_resp1_feedback_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    crit_resp1_feedback_Simon.status = FINISHED
                    crit_resp1_feedback_Simon.setAutoDraw(False)
            
            # *crit_resp2_feedback_Simon* updates
            
            # if crit_resp2_feedback_Simon is starting this frame...
            if crit_resp2_feedback_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_resp2_feedback_Simon.frameNStart = frameN  # exact frame index
                crit_resp2_feedback_Simon.tStart = t  # local t and not account for scr refresh
                crit_resp2_feedback_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_resp2_feedback_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_resp2_feedback_Simon.status = STARTED
                crit_resp2_feedback_Simon.setAutoDraw(True)
            
            # if crit_resp2_feedback_Simon is active this frame...
            if crit_resp2_feedback_Simon.status == STARTED:
                # update params
                pass
            
            # if crit_resp2_feedback_Simon is stopping this frame...
            if crit_resp2_feedback_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_resp2_feedback_Simon.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_resp2_feedback_Simon.tStop = t  # not accounting for scr refresh
                    crit_resp2_feedback_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_resp2_feedback_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    crit_resp2_feedback_Simon.status = FINISHED
                    crit_resp2_feedback_Simon.setAutoDraw(False)
            
            # *crit_feedback_text_Simon* updates
            
            # if crit_feedback_text_Simon is starting this frame...
            if crit_feedback_text_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback_text_Simon.frameNStart = frameN  # exact frame index
                crit_feedback_text_Simon.tStart = t  # local t and not account for scr refresh
                crit_feedback_text_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback_text_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback_text_Simon.status = STARTED
                crit_feedback_text_Simon.setAutoDraw(True)
            
            # if crit_feedback_text_Simon is active this frame...
            if crit_feedback_text_Simon.status == STARTED:
                # update params
                pass
            
            # if crit_feedback_text_Simon is stopping this frame...
            if crit_feedback_text_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback_text_Simon.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback_text_Simon.tStop = t  # not accounting for scr refresh
                    crit_feedback_text_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback_text_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback_text_Simon.status = FINISHED
                    crit_feedback_text_Simon.setAutoDraw(False)
            
            # *crit_feedback_text2_Simon* updates
            
            # if crit_feedback_text2_Simon is starting this frame...
            if crit_feedback_text2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback_text2_Simon.frameNStart = frameN  # exact frame index
                crit_feedback_text2_Simon.tStart = t  # local t and not account for scr refresh
                crit_feedback_text2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback_text2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback_text2_Simon.status = STARTED
                crit_feedback_text2_Simon.setAutoDraw(True)
            
            # if crit_feedback_text2_Simon is active this frame...
            if crit_feedback_text2_Simon.status == STARTED:
                # update params
                pass
            
            # if crit_feedback_text2_Simon is stopping this frame...
            if crit_feedback_text2_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback_text2_Simon.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback_text2_Simon.tStop = t  # not accounting for scr refresh
                    crit_feedback_text2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback_text2_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback_text2_Simon.status = FINISHED
                    crit_feedback_text2_Simon.setAutoDraw(False)
            
            # *crit_feedback1_Simon* updates
            
            # if crit_feedback1_Simon is starting this frame...
            if crit_feedback1_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback1_Simon.frameNStart = frameN  # exact frame index
                crit_feedback1_Simon.tStart = t  # local t and not account for scr refresh
                crit_feedback1_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback1_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback1_Simon.status = STARTED
                crit_feedback1_Simon.setAutoDraw(True)
            
            # if crit_feedback1_Simon is active this frame...
            if crit_feedback1_Simon.status == STARTED:
                # update params
                pass
            
            # if crit_feedback1_Simon is stopping this frame...
            if crit_feedback1_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback1_Simon.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback1_Simon.tStop = t  # not accounting for scr refresh
                    crit_feedback1_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback1_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback1_Simon.status = FINISHED
                    crit_feedback1_Simon.setAutoDraw(False)
            
            # *crit_feedback2_Simon* updates
            
            # if crit_feedback2_Simon is starting this frame...
            if crit_feedback2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_feedback2_Simon.frameNStart = frameN  # exact frame index
                crit_feedback2_Simon.tStart = t  # local t and not account for scr refresh
                crit_feedback2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_feedback2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_feedback2_Simon.status = STARTED
                crit_feedback2_Simon.setAutoDraw(True)
            
            # if crit_feedback2_Simon is active this frame...
            if crit_feedback2_Simon.status == STARTED:
                # update params
                pass
            
            # if crit_feedback2_Simon is stopping this frame...
            if crit_feedback2_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_feedback2_Simon.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_feedback2_Simon.tStop = t  # not accounting for scr refresh
                    crit_feedback2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_feedback2_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    crit_feedback2_Simon.status = FINISHED
                    crit_feedback2_Simon.setAutoDraw(False)
            
            # *crit_score_heading2_Simon* updates
            
            # if crit_score_heading2_Simon is starting this frame...
            if crit_score_heading2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_heading2_Simon.frameNStart = frameN  # exact frame index
                crit_score_heading2_Simon.tStart = t  # local t and not account for scr refresh
                crit_score_heading2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_heading2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_heading2_Simon.status = STARTED
                crit_score_heading2_Simon.setAutoDraw(True)
            
            # if crit_score_heading2_Simon is active this frame...
            if crit_score_heading2_Simon.status == STARTED:
                # update params
                pass
            
            # if crit_score_heading2_Simon is stopping this frame...
            if crit_score_heading2_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_score_heading2_Simon.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_score_heading2_Simon.tStop = t  # not accounting for scr refresh
                    crit_score_heading2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_score_heading2_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    crit_score_heading2_Simon.status = FINISHED
                    crit_score_heading2_Simon.setAutoDraw(False)
            
            # *crit_score_value2_Simon* updates
            
            # if crit_score_value2_Simon is starting this frame...
            if crit_score_value2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                crit_score_value2_Simon.frameNStart = frameN  # exact frame index
                crit_score_value2_Simon.tStart = t  # local t and not account for scr refresh
                crit_score_value2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_score_value2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_score_value2_Simon.status = STARTED
                crit_score_value2_Simon.setAutoDraw(True)
            
            # if crit_score_value2_Simon is active this frame...
            if crit_score_value2_Simon.status == STARTED:
                # update params
                pass
            
            # if crit_score_value2_Simon is stopping this frame...
            if crit_score_value2_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_score_value2_Simon.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_score_value2_Simon.tStop = t  # not accounting for scr refresh
                    crit_score_value2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_score_value2_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    crit_score_value2_Simon.status = FINISHED
                    crit_score_value2_Simon.setAutoDraw(False)
            
            # *crit_time_remaining2_Simon* updates
            
            # if crit_time_remaining2_Simon is starting this frame...
            if crit_time_remaining2_Simon.status == NOT_STARTED and t >= 0-frameTolerance:
                # keep track of start time/frame for later
                crit_time_remaining2_Simon.frameNStart = frameN  # exact frame index
                crit_time_remaining2_Simon.tStart = t  # local t and not account for scr refresh
                crit_time_remaining2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(crit_time_remaining2_Simon, 'tStartRefresh')  # time at next scr refresh
                # update status
                crit_time_remaining2_Simon.status = STARTED
                crit_time_remaining2_Simon.setAutoDraw(True)
            
            # if crit_time_remaining2_Simon is active this frame...
            if crit_time_remaining2_Simon.status == STARTED:
                # update params
                crit_time_remaining2_Simon.setProgress(timeRemaining, log=False)
            
            # if crit_time_remaining2_Simon is stopping this frame...
            if crit_time_remaining2_Simon.status == STARTED:
                # is it time to stop? (based on global clock, using actual start)
                if tThisFlipGlobal > crit_time_remaining2_Simon.tStartRefresh + 1-frameTolerance:
                    # keep track of stop time/frame for later
                    crit_time_remaining2_Simon.tStop = t  # not accounting for scr refresh
                    crit_time_remaining2_Simon.tStopRefresh = tThisFlipGlobal  # on global time
                    crit_time_remaining2_Simon.frameNStop = frameN  # exact frame index
                    # update status
                    crit_time_remaining2_Simon.status = FINISHED
                    crit_time_remaining2_Simon.setAutoDraw(False)
            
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
                    currentRoutine=crit_feedback_Simon,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                crit_feedback_Simon.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if crit_feedback_Simon.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in crit_feedback_Simon.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "crit_feedback_Simon" ---
        for thisComponent in crit_feedback_Simon.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for crit_feedback_Simon
        crit_feedback_Simon.tStop = globalClock.getTime(format='float')
        crit_feedback_Simon.tStopRefresh = tThisFlipGlobal
        # Run 'End Routine' code from crit_feedback_data_Simon
        # Store trial type data
        if trialClock.getTime() <= crit_time:
            if ACC:
                if trial_type == "Fully_Congruent":
                    Fully_Congruent_Correct += 1
                if trial_type == "Fully_Incongruent":
                    Fully_Incongruent_Correct += 1
                if trial_type == "StimCongruent_RespIncongruent":
                    StimCongruent_RespIncongruent_Correct += 1
                if trial_type == "StimIncongruent_RespCongruent":
                    StimIncongruent_RespCongruent_Correct += 1
            elif not ACC:
                if trial_type == "Fully_Congruent":
                    Fully_Congruent_Incorrect += 1
                if trial_type == "Fully_Incongruent":
                    Fully_Incongruent_Incorrect += 1
                if trial_type == "StimCongruent_RespIncongruent":
                    StimCongruent_RespIncongruent_Incorrect += 1
                if trial_type == "StimIncongruent_RespCongruent":
                    StimIncongruent_RespCongruent_Incorrect += 1
        # using non-slip timing so subtract the expected duration of this Routine (unless ended on request)
        if crit_feedback_Simon.maxDurationReached:
            routineTimer.addTime(-crit_feedback_Simon.maxDuration)
        elif crit_feedback_Simon.forceEnded:
            routineTimer.reset()
        else:
            routineTimer.addTime(-1.000000)
        # mark thisCritical_loop_Simon as finished
        if hasattr(thisCritical_loop_Simon, 'status'):
            thisCritical_loop_Simon.status = FINISHED
        # if awaiting a pause, pause now
        if critical_loop_Simon.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            critical_loop_Simon.status = STARTED
        thisExp.nextEntry()
        
    # completed 999 repeats of 'critical_loop_Simon'
    critical_loop_Simon.status = FINISHED
    
    if thisSession is not None:
        # if running in a Session with a Liaison client, send data up to now
        thisSession.sendExperimentData()
    
    # --- Prepare to start Routine "finished_Simon" ---
    # create an object to store info about Routine finished_Simon
    finished_Simon = data.Routine(
        name='finished_Simon',
        components=[finished_text_Simon, finished_text2_Simon, final_score_Simon, final_score_vlaue_Simon],
    )
    finished_Simon.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    final_score_vlaue_Simon.setText(score)
    # Run 'Begin Routine' code from save_final_data_Simon
    #Save final scores
    thisExp.addData("Fully Congruent Correct",Fully_Congruent_Correct)
    thisExp.addData("Fully Congruent Incorrect",Fully_Congruent_Incorrect)
    
    thisExp.addData("Fully Incongruent Correct",Fully_Incongruent_Correct)
    thisExp.addData("Fully Incongruent Incorrect",Fully_Incongruent_Incorrect)
    
    thisExp.addData("StimCongruent RespIncongruent Correct",StimCongruent_RespIncongruent_Correct)
    thisExp.addData("StimCongruent RespIncongruent Incorrect",StimCongruent_RespIncongruent_Incorrect)
    
    thisExp.addData("StimIncongruent RespCongruent Correct",StimIncongruent_RespCongruent_Correct)
    thisExp.addData("StimIncongruent RespCongruent Incorrect",StimIncongruent_RespCongruent_Incorrect)
    
    total_correct = Fully_Congruent_Correct + Fully_Incongruent_Correct + StimCongruent_RespIncongruent_Correct + StimIncongruent_RespCongruent_Correct
    total_incorrect = Fully_Congruent_Incorrect + Fully_Incongruent_Incorrect + StimCongruent_RespIncongruent_Incorrect + StimIncongruent_RespCongruent_Incorrect
    
    thisExp.addData("Total Correct",total_correct)
    thisExp.addData("Total Incorrect",total_incorrect)
    
    thisExp.addData("Final Score",score)
    thisExp.addData("PracRepeats",PracRepeats)
    
    # Save completion time
    CompletionTime = runningClock.getTime() / 60
    thisExp.addData("Completion Time",CompletionTime)
    thisExp.addData("Task","Simon")
    TotalCompletionTime = globalClock.getTime() / 60
    thisExp.addData("Total Completion Time",TotalCompletionTime)
    
    # store start times for finished_Simon
    finished_Simon.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    finished_Simon.tStart = globalClock.getTime(format='float')
    finished_Simon.status = STARTED
    finished_Simon.maxDuration = 6
    # keep track of which components have finished
    finished_SimonComponents = finished_Simon.components
    for thisComponent in finished_Simon.components:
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
    
    # --- Run Routine "finished_Simon" ---
    thisExp.currentRoutine = finished_Simon
    finished_Simon.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
        # get current time
        t = routineTimer.getTime()
        tThisFlip = win.getFutureFlipTime(clock=routineTimer)
        tThisFlipGlobal = win.getFutureFlipTime(clock=None)
        frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
        # update/draw components on each frame
        # is it time to end the Routine? (based on local clock)
        if tThisFlip > finished_Simon.maxDuration-frameTolerance:
            finished_Simon.maxDurationReached = True
            continueRoutine = False
        
        # *finished_text_Simon* updates
        
        # if finished_text_Simon is starting this frame...
        if finished_text_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            finished_text_Simon.frameNStart = frameN  # exact frame index
            finished_text_Simon.tStart = t  # local t and not account for scr refresh
            finished_text_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(finished_text_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            finished_text_Simon.status = STARTED
            finished_text_Simon.setAutoDraw(True)
        
        # if finished_text_Simon is active this frame...
        if finished_text_Simon.status == STARTED:
            # update params
            pass
        
        # *finished_text2_Simon* updates
        
        # if finished_text2_Simon is starting this frame...
        if finished_text2_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            finished_text2_Simon.frameNStart = frameN  # exact frame index
            finished_text2_Simon.tStart = t  # local t and not account for scr refresh
            finished_text2_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(finished_text2_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            finished_text2_Simon.status = STARTED
            finished_text2_Simon.setAutoDraw(True)
        
        # if finished_text2_Simon is active this frame...
        if finished_text2_Simon.status == STARTED:
            # update params
            pass
        
        # *final_score_Simon* updates
        
        # if final_score_Simon is starting this frame...
        if final_score_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            final_score_Simon.frameNStart = frameN  # exact frame index
            final_score_Simon.tStart = t  # local t and not account for scr refresh
            final_score_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(final_score_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            final_score_Simon.status = STARTED
            final_score_Simon.setAutoDraw(True)
        
        # if final_score_Simon is active this frame...
        if final_score_Simon.status == STARTED:
            # update params
            pass
        
        # *final_score_vlaue_Simon* updates
        
        # if final_score_vlaue_Simon is starting this frame...
        if final_score_vlaue_Simon.status == NOT_STARTED and t >= 0.0-frameTolerance:
            # keep track of start time/frame for later
            final_score_vlaue_Simon.frameNStart = frameN  # exact frame index
            final_score_vlaue_Simon.tStart = t  # local t and not account for scr refresh
            final_score_vlaue_Simon.tStartRefresh = tThisFlipGlobal  # on global time
            win.timeOnFlip(final_score_vlaue_Simon, 'tStartRefresh')  # time at next scr refresh
            # update status
            final_score_vlaue_Simon.status = STARTED
            final_score_vlaue_Simon.setAutoDraw(True)
        
        # if final_score_vlaue_Simon is active this frame...
        if final_score_vlaue_Simon.status == STARTED:
            # update params
            pass
        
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
                currentRoutine=finished_Simon,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            finished_Simon.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if finished_Simon.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in finished_Simon.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "finished_Simon" ---
    for thisComponent in finished_Simon.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for finished_Simon
    finished_Simon.tStop = globalClock.getTime(format='float')
    finished_Simon.tStopRefresh = tThisFlipGlobal
    thisExp.nextEntry()
    # the Routine "finished_Simon" was not non-slip safe, so reset the non-slip timer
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

#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""
This experiment was created using PsychoPy3 Experiment Builder (v2026.2.4),
    on November 20, 2026, at 13:38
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
psychopyVersion = '2026.2.4'
expName = 'final_project'  # from the Builder filename that created this script
expVersion = ''
# a list of functions to run when the experiment ends (starts off blank)
runAtExit = []
# information about this experiment
expInfo = {
    'participant': f"{randint(0, 999999):06.0f}",
    'session': '001',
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
    # replace default participant ID
    if prefs.piloting['replaceParticipantID']:
        expInfo['participant'] = 'pilot'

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
    filename = 'data/' + expInfo['participant'] + '_' + expName + '_' + expInfo['date']
    # make sure filename is relative to dataDir
    if os.path.isabs(filename):
        dataDir = os.path.commonprefix([dataDir, filename])
        filename = os.path.relpath(filename, dataDir)
    
    # an ExperimentHandler isn't essential but helps with data saving
    thisExp = data.ExperimentHandler(
        name=expName, version=expVersion,
        extraInfo=expInfo, runtimeInfo=None,
        originPath='C:\\Users\\Ezekiel\\Desktop\\186c-final\\Group 1 for export\\group1_experiment_lastrun.py',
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
            winType='pyglet', allowGUI=False, allowStencil=True,
            monitor='testMonitor', color=[0,0,0], colorSpace='rgb',
            backgroundImage='', backgroundFit='none',
            blendMode='avg', useFBO=True,
            units='norm',
            checkTiming=False  # we're going to do this ourselves in a moment
        )
    else:
        # if we have a window, just set the attributes which are safe to set
        win.color = [0,0,0]
        win.colorSpace = 'rgb'
        win.backgroundImage = ''
        win.backgroundFit = 'none'
        win.units = 'norm'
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
    
    # --- Initialize components for Routine "new_phase" ---
    new_phase_text = visual.TextBox2(
         win, text='', placeholder='Type here...', font='Arial',
         ori=0.0, pos=(0, 0), draggable=False,      letterHeight=0.1,
         size=(1.6, 0.5), borderWidth=2.0,
         color='white', colorSpace='rgb',
         opacity=None,
         bold=False, italic=False,
         lineSpacing=1.0, speechPoint=None,
         padding=0.0, alignment='center',
         anchor='center', overflow='visible',
         fillColor=None, borderColor=None,
         flipHoriz=False, flipVert=False, 
         languageStyle='LTR',
         formattingSyntax='md',
         editable=False,
         name='new_phase_text',
         depth=-1, autoLog=True,
    )
    new_phase_kb = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "instructions_encoding" ---
    # Run 'Begin Experiment' code from initialization
    import csv
    import glob
    import random as r
    import numpy as np
    import pandas as pd
    from statistics import NormalDist
    
    
    dev_mode=False
    encode_time=0.1
    keyword_color='black'
    r.seed(expInfo['participant'].lower())
    
    n_blocks=5
    
    conditions_filename='stimuli/conditions.csv'
    stimulus_filename='stimuli/stimulusdata.csv'
    practice_stimulus_filename='stimuli/practice.csv'
    
    done=False
    with open(conditions_filename,mode="r",newline='', encoding="utf-8") as file:
        reader = csv.reader(file)
        for row in reader:
            if row[1]==expInfo['participant'].lower():
                condition=row[2]
                #print(row[1],row[2])
                done=True
                break
        if not done:
            raise ValueError(f"Participant \"{expInfo['participant']}\" not found")
    
    
    #print(glob.glob('*'))
    
    with open(stimulus_filename, mode="r",newline='',encoding="utf-8") as file:
        reader = csv.reader(file)
        reader = [row for row in reader]
        n_rows=len(reader)
        word_cols=[0,1,2,3,4,5]
        try:
            condition=int(condition)
        except:
            raise ValueError(f'Condition is {condition}. Condition must be integer or integer-convertible')
        correct_cols=[0,3,5]
        if condition==0:
            sentence_cols=[6,8,9]
        elif condition==1:
            sentence_cols=[7,8,10]
        else:
            raise ValueError(f"Condition is {condition}. Condition must be 0 or 1")
        if n_rows % n_blocks:
            raise ValueError(f"There are {n_rows} rows and {n_blocks} blocks. The number of rows should be divisible by the number of blocks.")
        r_order=np.arange(n_rows)
        r.shuffle(r_order)
        
    #
    #    sentence_list=[row[i] for row in reader for i in sentence_cols]
    #    word_list=[row[i] for row in reader for i in word_cols]
    #    correct_list=[i in correct_cols for row in reader for i in word_cols]
        sentence_list=[reader[r_order[i]][j] for i in range(n_rows) for j in sentence_cols]
        word_list=[reader[r_order[i]][j] for i in range(n_rows) for j in word_cols]
        correct_list=[j in correct_cols for i in range(n_rows) for j in word_cols]
    
    
    
    n_sentences=len(sentence_list)
    n_words=len(word_list)
    
    if n_sentences>n_words:
        raise ValueError(f"n_sentences={n_sentences} must be less than or equal to n_words={n_words}")
    
    #instructions_reformatted=f'You are about to see a series of sentences. Read each sentence and take note of the {keyword_color} word. You will be asked to recall the {keyword_color} word.\n\nExample: The quick brown fox [color={keyword_color}]jumps[/color] over the lazy dog.\n\nPress the spacebar to continue.'
    #
    if n_words % n_blocks or n_sentences % n_blocks:
        raise ValueError(f"There are {n_words} words and {n_blocks} blocks. The number of words should be divisible by the number of blocks.")
    s_perblock=n_sentences//n_blocks
    w_perblock=n_words//n_blocks
    
    
    
    if dev_mode:
        print(n_blocks, s_perblock,w_perblock)
        print(n_sentences,len(sentence_list),sentence_list)
        print(n_words,len(word_list),word_list)
        print(correct_list)
        print(f"s={n_sentences/n_words}")
        for i in range(n_words):
            print(i,word_list[i],correct_list[i])
      
    s_order=np.arange(n_sentences)
    w_order=np.arange(n_words)
    
    for i in range(0,n_sentences,s_perblock):
        np.random.shuffle(s_order[i:i+s_perblock])
    for i in range(0,n_words,w_perblock):
        np.random.shuffle(w_order[i:i+w_perblock])
        
    with open(practice_stimulus_filename, mode="r",newline='',encoding="utf-8") as file:
        reader = csv.reader(file)
        reader = [row for row in reader]
        practice_sentences=[row[2] for row in reader]
        practice_words=[row[i]  for i in range(2) for row in reader]
        ps_order=np.arange(len(practice_sentences))
        np.random.shuffle(ps_order)
        pw_order=np.arange(len(practice_words))
        np.random.shuffle(pw_order)
    
    
    instructions_encoding_text = visual.TextBox2(
         win, text='', placeholder='Type here...', font='Arial',
         ori=0.0, pos=(0, 0), draggable=False,      letterHeight=0.1,
         size=(1.6, 1), borderWidth=2.0,
         color='white', colorSpace='rgb',
         opacity=None,
         bold=False, italic=False,
         lineSpacing=1.0, speechPoint=None,
         padding=0.0, alignment='center',
         anchor='center', overflow='visible',
         fillColor=None, borderColor=None,
         flipHoriz=False, flipVert=False, 
         languageStyle='LTR',
         formattingSyntax='md',
         editable=False,
         name='instructions_encoding_text',
         depth=-1, autoLog=True,
    )
    key_resp_encoding_instructions = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "encoding" ---
    encoding_text = visual.TextBox2(
         win, text='', placeholder='Type here...', font='Arial',
         ori=0.0, pos=(0, 0), draggable=False,      letterHeight=0.1,
         size=(1.6, 1), borderWidth=2.0,
         color='white', colorSpace='rgb',
         opacity=None,
         bold=False, italic=False,
         lineSpacing=1.0, speechPoint=None,
         padding=0.0, alignment='center',
         anchor='center', overflow='visible',
         fillColor=None, borderColor=None,
         flipHoriz=False, flipVert=False, 
         languageStyle='LTR',
         formattingSyntax='md',
         editable=False,
         name='encoding_text',
         depth=0, autoLog=True,
    )
    
    # --- Initialize components for Routine "instructions_test" ---
    instructions_test_text = visual.TextBox2(
         win, text='You are about to see a series of words. Indicate whether you saw the word in the previous sentence list and your confidence in your response as follows:\n\n1: Confident No\n2: Unsure No\n3: Unsure Yes\n4: Confident Yes\n\nPress the spacebar to continue.', placeholder='Type here...', font='Arial',
         ori=0.0, pos=(0, 0), draggable=False,      letterHeight=0.1,
         size=1.0, borderWidth=2.0,
         color='white', colorSpace='rgb',
         opacity=None,
         bold=False, italic=False,
         lineSpacing=1.0, speechPoint=None,
         padding=0.0, alignment='center',
         anchor='center', overflow='visible',
         fillColor=None, borderColor=None,
         flipHoriz=False, flipVert=False, 
         languageStyle='LTR',
         formattingSyntax='md',
         editable=False,
         name='instructions_test_text',
         depth=0, autoLog=True,
    )
    key_resp_test_instructions = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    
    # --- Initialize components for Routine "test" ---
    # Run 'Begin Experiment' code from test_code
    data_array=[[None,None,None,None] for word in range(n_words)]
    if dev_mode:
        #i=(block_loop.thisN-1)*w_perblock+encoding_loop.thisN
        #data_array=[[None,None,None,None,word_list[word_order[i]]] for i in range(n_words)]
        #deprecated
        pass
    response_type_temp={1:['1'],2:['2'],3:['3'],4:['4']}
    response_type={value:key for key,value_list in response_type_temp.items() for value in value_list}
    valid_keys=[key for key in response_type]
    
    
    test_text = visual.TextBox2(
         win, text='', placeholder='Type here...', font='Arial',
         ori=0.0, pos=(0, 0), draggable=False,      letterHeight=0.1,
         size=(1.6, 1), borderWidth=2.0,
         color='white', colorSpace='rgb',
         opacity=None,
         bold=False, italic=False,
         lineSpacing=1.0, speechPoint=None,
         padding=0.0, alignment='center',
         anchor='center', overflow='visible',
         fillColor=None, borderColor=None,
         flipHoriz=False, flipVert=False, 
         languageStyle='LTR',
         formattingSyntax='md',
         editable=False,
         name='test_text',
         depth=-1, autoLog=True,
    )
    key_resp_test = keyboard.Keyboard(deviceName='defaultKeyboard', backend='PsychToolbox')
    instructions_small = visual.TextBox2(
         win, text="Indicate whether you've seen the above word and your confidence in your response.\n1: Confident No   2: Unsure No   3: Unsure Yes   4: Confident Yes", placeholder='Type here...', font='Arial',
         ori=0.0, pos=(0, -0.8), draggable=False,      letterHeight=0.05,
         size=(1.8, 0.5), borderWidth=2.0,
         color='white', colorSpace='rgb',
         opacity=None,
         bold=False, italic=False,
         lineSpacing=1.0, speechPoint=None,
         padding=0.0, alignment='center',
         anchor='center', overflow='visible',
         fillColor=None, borderColor=None,
         flipHoriz=False, flipVert=False, 
         languageStyle='LTR',
         formattingSyntax='md',
         editable=False,
         name='instructions_small',
         depth=-3, autoLog=True,
    )
    
    # --- Initialize components for Routine "result" ---
    result_textbox = visual.TextBox2(
         win, text='', placeholder='Type here...', font='Arial',
         ori=0.0, pos=(0, 0), draggable=False,      letterHeight=0.1,
         size=(1.6, 0.5), borderWidth=2.0,
         color='white', colorSpace='rgb',
         opacity=None,
         bold=False, italic=False,
         lineSpacing=1.0, speechPoint=None,
         padding=0.0, alignment='center',
         anchor='center', overflow='visible',
         fillColor=None, borderColor=None,
         flipHoriz=False, flipVert=False, 
         languageStyle='LTR',
         formattingSyntax='md',
         editable=False,
         name='result_textbox',
         depth=-1, autoLog=True,
    )
    
    # --- Initialize components for Routine "write_data" ---
    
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
    
    # set up handler to look after randomisation of conditions etc
    block_loop = data.TrialHandler2(
        name='block_loop',
        nReps=n_blocks+1, 
        method='sequential', 
        extraInfo=expInfo, 
        originPath=-1, 
        trialList=[None], 
        seed=None, 
        isTrials=False, 
    )
    thisExp.addLoop(block_loop)  # add the loop to the experiment
    thisBlock_loop = block_loop.trialList[0]  # so we can initialise stimuli with some values
    # abbreviate parameter names if possible (e.g. rgb = thisBlock_loop.rgb)
    if thisBlock_loop != None:
        for paramName in thisBlock_loop:
            globals()[paramName] = thisBlock_loop[paramName]
    
    for thisBlock_loop in block_loop:
        block_loop.status = STARTED
        if hasattr(thisBlock_loop, 'status'):
            thisBlock_loop.status = STARTED
        currentLoop = block_loop
        thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
        # abbreviate parameter names if possible (e.g. rgb = thisBlock_loop.rgb)
        if thisBlock_loop != None:
            for paramName in thisBlock_loop:
                globals()[paramName] = thisBlock_loop[paramName]
        
        # --- Prepare to start Routine "new_phase" ---
        # create an object to store info about Routine new_phase
        new_phase = data.Routine(
            name='new_phase',
            components=[new_phase_text, new_phase_kb],
        )
        new_phase.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from new_phase_code
        if block_loop.thisN==0:
            new_phase_str='Welcome to the practice phase. You will begin with a series of practice trials before beginning the actual experiment. Press the spacebar to continue.'
        else:
            new_phase_str=f'This is the beginning of phase {block_loop.thisN}. Please take a few seconds to look away from the screen. Press the space bar when you are ready continue.'
        new_phase_text.reset()
        new_phase_text.setText(new_phase_str)
        # create starting attributes for new_phase_kb
        new_phase_kb.keys = []
        new_phase_kb.rt = []
        _new_phase_kb_allKeys = []
        # store start times for new_phase
        new_phase.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        new_phase.tStart = globalClock.getTime(format='float')
        new_phase.status = STARTED
        thisExp.addData('new_phase.started', new_phase.tStart)
        new_phase.maxDuration = None
        # keep track of which components have finished
        new_phaseComponents = new_phase.components
        for thisComponent in new_phase.components:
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
        
        # --- Run Routine "new_phase" ---
        thisExp.currentRoutine = new_phase
        new_phase.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisBlock_loop, 'status') and thisBlock_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *new_phase_text* updates
            
            # if new_phase_text is starting this frame...
            if new_phase_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                new_phase_text.frameNStart = frameN  # exact frame index
                new_phase_text.tStart = t  # local t and not account for scr refresh
                new_phase_text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(new_phase_text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'new_phase_text.started')
                # update status
                new_phase_text.status = STARTED
                new_phase_text.setAutoDraw(True)
            
            # if new_phase_text is active this frame...
            if new_phase_text.status == STARTED:
                # update params
                pass
            
            # *new_phase_kb* updates
            waitOnFlip = False
            
            # if new_phase_kb is starting this frame...
            if new_phase_kb.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                new_phase_kb.frameNStart = frameN  # exact frame index
                new_phase_kb.tStart = t  # local t and not account for scr refresh
                new_phase_kb.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(new_phase_kb, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'new_phase_kb.started')
                # update status
                new_phase_kb.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(new_phase_kb.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(new_phase_kb.clearEvents, eventType='keyboard')  # clear events on next screen flip
            if new_phase_kb.status == STARTED and not waitOnFlip:
                theseKeys = new_phase_kb.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _new_phase_kb_allKeys.extend(theseKeys)
                if len(_new_phase_kb_allKeys):
                    new_phase_kb.keys = _new_phase_kb_allKeys[-1].name  # just the last key pressed
                    new_phase_kb.rt = _new_phase_kb_allKeys[-1].rt
                    new_phase_kb.duration = _new_phase_kb_allKeys[-1].duration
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
                    currentRoutine=new_phase,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                new_phase.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if new_phase.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in new_phase.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "new_phase" ---
        for thisComponent in new_phase.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for new_phase
        new_phase.tStop = globalClock.getTime(format='float')
        new_phase.tStopRefresh = tThisFlipGlobal
        thisExp.addData('new_phase.stopped', new_phase.tStop)
        # check responses
        if new_phase_kb.keys in ['', [], None]:  # No response was made
            new_phase_kb.keys = None
        block_loop.addData('new_phase_kb.keys',new_phase_kb.keys)
        if new_phase_kb.keys != None:  # we had a response
            block_loop.addData('new_phase_kb.rt', new_phase_kb.rt)
            block_loop.addData('new_phase_kb.duration', new_phase_kb.duration)
        # the Routine "new_phase" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # --- Prepare to start Routine "instructions_encoding" ---
        # create an object to store info about Routine instructions_encoding
        instructions_encoding = data.Routine(
            name='instructions_encoding',
            components=[instructions_encoding_text, key_resp_encoding_instructions],
        )
        instructions_encoding.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        # Run 'Begin Routine' code from initialization
        instructions_reformatted='You are about to see a series of sentences. You will be asked to recall words in the sentences.'
        n_repeats=s_perblock
        if block_loop.thisN==0:
            instructions_reformatted+='\n\nYou will first receive a series of practice trials, in which you will receive feedback.'
            n_repeats=len(practice_sentences)
        instructions_reformatted+='\n\nPress the spacebar to continue.'
        instructions_encoding_text.reset()
        # create starting attributes for key_resp_encoding_instructions
        key_resp_encoding_instructions.keys = []
        key_resp_encoding_instructions.rt = []
        _key_resp_encoding_instructions_allKeys = []
        # store start times for instructions_encoding
        instructions_encoding.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        instructions_encoding.tStart = globalClock.getTime(format='float')
        instructions_encoding.status = STARTED
        thisExp.addData('instructions_encoding.started', instructions_encoding.tStart)
        instructions_encoding.maxDuration = None
        # keep track of which components have finished
        instructions_encodingComponents = instructions_encoding.components
        for thisComponent in instructions_encoding.components:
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
        
        # --- Run Routine "instructions_encoding" ---
        thisExp.currentRoutine = instructions_encoding
        instructions_encoding.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisBlock_loop, 'status') and thisBlock_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *instructions_encoding_text* updates
            
            # if instructions_encoding_text is starting this frame...
            if instructions_encoding_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                instructions_encoding_text.frameNStart = frameN  # exact frame index
                instructions_encoding_text.tStart = t  # local t and not account for scr refresh
                instructions_encoding_text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(instructions_encoding_text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'instructions_encoding_text.started')
                # update status
                instructions_encoding_text.status = STARTED
                instructions_encoding_text.setAutoDraw(True)
            
            # if instructions_encoding_text is active this frame...
            if instructions_encoding_text.status == STARTED:
                # update params
                instructions_encoding_text.setText(instructions_reformatted, log=False)
            
            # *key_resp_encoding_instructions* updates
            waitOnFlip = False
            
            # if key_resp_encoding_instructions is starting this frame...
            if key_resp_encoding_instructions.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_encoding_instructions.frameNStart = frameN  # exact frame index
                key_resp_encoding_instructions.tStart = t  # local t and not account for scr refresh
                key_resp_encoding_instructions.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_encoding_instructions, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_encoding_instructions.started')
                # update status
                key_resp_encoding_instructions.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_encoding_instructions.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(key_resp_encoding_instructions.clearEvents, eventType='keyboard')  # clear events on next screen flip
            if key_resp_encoding_instructions.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_encoding_instructions.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_encoding_instructions_allKeys.extend(theseKeys)
                if len(_key_resp_encoding_instructions_allKeys):
                    key_resp_encoding_instructions.keys = _key_resp_encoding_instructions_allKeys[-1].name  # just the last key pressed
                    key_resp_encoding_instructions.rt = _key_resp_encoding_instructions_allKeys[-1].rt
                    key_resp_encoding_instructions.duration = _key_resp_encoding_instructions_allKeys[-1].duration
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
                    currentRoutine=instructions_encoding,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                instructions_encoding.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if instructions_encoding.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in instructions_encoding.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "instructions_encoding" ---
        for thisComponent in instructions_encoding.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for instructions_encoding
        instructions_encoding.tStop = globalClock.getTime(format='float')
        instructions_encoding.tStopRefresh = tThisFlipGlobal
        thisExp.addData('instructions_encoding.stopped', instructions_encoding.tStop)
        # check responses
        if key_resp_encoding_instructions.keys in ['', [], None]:  # No response was made
            key_resp_encoding_instructions.keys = None
        block_loop.addData('key_resp_encoding_instructions.keys',key_resp_encoding_instructions.keys)
        if key_resp_encoding_instructions.keys != None:  # we had a response
            block_loop.addData('key_resp_encoding_instructions.rt', key_resp_encoding_instructions.rt)
            block_loop.addData('key_resp_encoding_instructions.duration', key_resp_encoding_instructions.duration)
        # the Routine "instructions_encoding" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # set up handler to look after randomisation of conditions etc
        encoding_loop = data.TrialHandler2(
            name='encoding_loop',
            nReps=n_repeats, 
            method='sequential', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=[None], 
            seed=None, 
            isTrials=False, 
        )
        thisExp.addLoop(encoding_loop)  # add the loop to the experiment
        thisEncoding_loop = encoding_loop.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisEncoding_loop.rgb)
        if thisEncoding_loop != None:
            for paramName in thisEncoding_loop:
                globals()[paramName] = thisEncoding_loop[paramName]
        
        for thisEncoding_loop in encoding_loop:
            encoding_loop.status = STARTED
            if hasattr(thisEncoding_loop, 'status'):
                thisEncoding_loop.status = STARTED
            currentLoop = encoding_loop
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            # abbreviate parameter names if possible (e.g. rgb = thisEncoding_loop.rgb)
            if thisEncoding_loop != None:
                for paramName in thisEncoding_loop:
                    globals()[paramName] = thisEncoding_loop[paramName]
            
            # --- Prepare to start Routine "encoding" ---
            # create an object to store info about Routine encoding
            encoding = data.Routine(
                name='encoding',
                components=[encoding_text],
            )
            encoding.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            encoding_text.reset()
            # Run 'Begin Routine' code from encoding_code
            
            if block_loop.thisN:
                i=(block_loop.thisN-1)*s_perblock+encoding_loop.thisN
                sentence_reformatted=sentence_list[s_order[i]]
                if dev_mode:
                    print(sentence_reformatted)
            else:
                sentence_reformatted=practice_sentences[ps_order[encoding_loop.thisN]]
            # store start times for encoding
            encoding.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            encoding.tStart = globalClock.getTime(format='float')
            encoding.status = STARTED
            thisExp.addData('encoding.started', encoding.tStart)
            encoding.maxDuration = None
            # keep track of which components have finished
            encodingComponents = encoding.components
            for thisComponent in encoding.components:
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
            
            # --- Run Routine "encoding" ---
            thisExp.currentRoutine = encoding
            encoding.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisEncoding_loop, 'status') and thisEncoding_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *encoding_text* updates
                
                # if encoding_text is starting this frame...
                if encoding_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    encoding_text.frameNStart = frameN  # exact frame index
                    encoding_text.tStart = t  # local t and not account for scr refresh
                    encoding_text.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(encoding_text, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'encoding_text.started')
                    # update status
                    encoding_text.status = STARTED
                    encoding_text.setAutoDraw(True)
                
                # if encoding_text is active this frame...
                if encoding_text.status == STARTED:
                    # update params
                    encoding_text.setText(sentence_reformatted, log=False)
                
                # if encoding_text is stopping this frame...
                if encoding_text.status == STARTED:
                    # is it time to stop? (based on global clock, using actual start)
                    if tThisFlipGlobal > encoding_text.tStartRefresh + encode_time-frameTolerance:
                        # keep track of stop time/frame for later
                        encoding_text.tStop = t  # not accounting for scr refresh
                        encoding_text.tStopRefresh = tThisFlipGlobal  # on global time
                        encoding_text.frameNStop = frameN  # exact frame index
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'encoding_text.stopped')
                        # update status
                        encoding_text.status = FINISHED
                        encoding_text.setAutoDraw(False)
                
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
                        currentRoutine=encoding,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    encoding.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if encoding.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in encoding.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "encoding" ---
            for thisComponent in encoding.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for encoding
            encoding.tStop = globalClock.getTime(format='float')
            encoding.tStopRefresh = tThisFlipGlobal
            thisExp.addData('encoding.stopped', encoding.tStop)
            # the Routine "encoding" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            # mark thisEncoding_loop as finished
            if hasattr(thisEncoding_loop, 'status'):
                thisEncoding_loop.status = FINISHED
            # if awaiting a pause, pause now
            if encoding_loop.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                encoding_loop.status = STARTED
        # completed n_repeats repeats of 'encoding_loop'
        encoding_loop.status = FINISHED
        
        
        # --- Prepare to start Routine "instructions_test" ---
        # create an object to store info about Routine instructions_test
        instructions_test = data.Routine(
            name='instructions_test',
            components=[instructions_test_text, key_resp_test_instructions],
        )
        instructions_test.status = NOT_STARTED
        continueRoutine = True
        # update component parameters for each repeat
        instructions_test_text.reset()
        instructions_test_text.setSize((1.6, 1))
        # create starting attributes for key_resp_test_instructions
        key_resp_test_instructions.keys = []
        key_resp_test_instructions.rt = []
        _key_resp_test_instructions_allKeys = []
        # Run 'Begin Routine' code from code
        if block_loop.thisN:
            n_repeats=w_perblock
        else:
            n_repeats=len(practice_words)
        # store start times for instructions_test
        instructions_test.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
        instructions_test.tStart = globalClock.getTime(format='float')
        instructions_test.status = STARTED
        thisExp.addData('instructions_test.started', instructions_test.tStart)
        instructions_test.maxDuration = None
        # keep track of which components have finished
        instructions_testComponents = instructions_test.components
        for thisComponent in instructions_test.components:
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
        
        # --- Run Routine "instructions_test" ---
        thisExp.currentRoutine = instructions_test
        instructions_test.forceEnded = routineForceEnded = not continueRoutine
        while continueRoutine:
            # if trial has changed, end Routine now
            if hasattr(thisBlock_loop, 'status') and thisBlock_loop.status == STOPPING:
                continueRoutine = False
            # get current time
            t = routineTimer.getTime()
            tThisFlip = win.getFutureFlipTime(clock=routineTimer)
            tThisFlipGlobal = win.getFutureFlipTime(clock=None)
            frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
            # update/draw components on each frame
            
            # *instructions_test_text* updates
            
            # if instructions_test_text is starting this frame...
            if instructions_test_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                instructions_test_text.frameNStart = frameN  # exact frame index
                instructions_test_text.tStart = t  # local t and not account for scr refresh
                instructions_test_text.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(instructions_test_text, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'instructions_test_text.started')
                # update status
                instructions_test_text.status = STARTED
                instructions_test_text.setAutoDraw(True)
            
            # if instructions_test_text is active this frame...
            if instructions_test_text.status == STARTED:
                # update params
                pass
            
            # *key_resp_test_instructions* updates
            waitOnFlip = False
            
            # if key_resp_test_instructions is starting this frame...
            if key_resp_test_instructions.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                # keep track of start time/frame for later
                key_resp_test_instructions.frameNStart = frameN  # exact frame index
                key_resp_test_instructions.tStart = t  # local t and not account for scr refresh
                key_resp_test_instructions.tStartRefresh = tThisFlipGlobal  # on global time
                win.timeOnFlip(key_resp_test_instructions, 'tStartRefresh')  # time at next scr refresh
                # add timestamp to datafile
                thisExp.timestampOnFlip(win, 'key_resp_test_instructions.started')
                # update status
                key_resp_test_instructions.status = STARTED
                # keyboard checking is just starting
                waitOnFlip = True
                win.callOnFlip(key_resp_test_instructions.clock.reset)  # t=0 on next screen flip
                win.callOnFlip(key_resp_test_instructions.clearEvents, eventType='keyboard')  # clear events on next screen flip
            if key_resp_test_instructions.status == STARTED and not waitOnFlip:
                theseKeys = key_resp_test_instructions.getKeys(keyList=['space'], ignoreKeys=["escape"], waitRelease=False)
                _key_resp_test_instructions_allKeys.extend(theseKeys)
                if len(_key_resp_test_instructions_allKeys):
                    key_resp_test_instructions.keys = _key_resp_test_instructions_allKeys[-1].name  # just the last key pressed
                    key_resp_test_instructions.rt = _key_resp_test_instructions_allKeys[-1].rt
                    key_resp_test_instructions.duration = _key_resp_test_instructions_allKeys[-1].duration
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
                    currentRoutine=instructions_test,
                )
                # skip the frame we paused on
                continue
            
            # has a Component requested the Routine to end?
            if not continueRoutine:
                instructions_test.forceEnded = routineForceEnded = True
            # has the Routine been forcibly ended?
            if instructions_test.forceEnded or routineForceEnded:
                break
            # has every Component finished?
            continueRoutine = False
            for thisComponent in instructions_test.components:
                if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                    continueRoutine = True
                    break  # at least one component has not yet finished
            
            # refresh the screen
            if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                win.flip()
        
        # --- Ending Routine "instructions_test" ---
        for thisComponent in instructions_test.components:
            if hasattr(thisComponent, "setAutoDraw"):
                thisComponent.setAutoDraw(False)
        # store stop times for instructions_test
        instructions_test.tStop = globalClock.getTime(format='float')
        instructions_test.tStopRefresh = tThisFlipGlobal
        thisExp.addData('instructions_test.stopped', instructions_test.tStop)
        # check responses
        if key_resp_test_instructions.keys in ['', [], None]:  # No response was made
            key_resp_test_instructions.keys = None
        block_loop.addData('key_resp_test_instructions.keys',key_resp_test_instructions.keys)
        if key_resp_test_instructions.keys != None:  # we had a response
            block_loop.addData('key_resp_test_instructions.rt', key_resp_test_instructions.rt)
            block_loop.addData('key_resp_test_instructions.duration', key_resp_test_instructions.duration)
        # the Routine "instructions_test" was not non-slip safe, so reset the non-slip timer
        routineTimer.reset()
        
        # set up handler to look after randomisation of conditions etc
        test_loop = data.TrialHandler2(
            name='test_loop',
            nReps=n_repeats, 
            method='sequential', 
            extraInfo=expInfo, 
            originPath=-1, 
            trialList=[None], 
            seed=None, 
            isTrials=True, 
        )
        thisExp.addLoop(test_loop)  # add the loop to the experiment
        thisTest_loop = test_loop.trialList[0]  # so we can initialise stimuli with some values
        # abbreviate parameter names if possible (e.g. rgb = thisTest_loop.rgb)
        if thisTest_loop != None:
            for paramName in thisTest_loop:
                globals()[paramName] = thisTest_loop[paramName]
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        
        for thisTest_loop in test_loop:
            test_loop.status = STARTED
            if hasattr(thisTest_loop, 'status'):
                thisTest_loop.status = STARTED
            currentLoop = test_loop
            thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # abbreviate parameter names if possible (e.g. rgb = thisTest_loop.rgb)
            if thisTest_loop != None:
                for paramName in thisTest_loop:
                    globals()[paramName] = thisTest_loop[paramName]
            
            # --- Prepare to start Routine "test" ---
            # create an object to store info about Routine test
            test = data.Routine(
                name='test',
                components=[test_text, key_resp_test, instructions_small],
            )
            test.status = NOT_STARTED
            continueRoutine = True
            # update component parameters for each repeat
            # Run 'Begin Routine' code from test_code
            if block_loop.thisN:
                i=(block_loop.thisN-1)*w_perblock+test_loop.thisN
                word=word_list[w_order[i]]
                n_repeats=w_perblock
            else:
                word=practice_words[pw_order[test_loop.thisN]]
                n_repeats=len(practice_words)
                
            doResponse=not block_loop.thisN
            test_text.reset()
            # create starting attributes for key_resp_test
            key_resp_test.keys = []
            key_resp_test.rt = []
            _key_resp_test_allKeys = []
            # allowedKeys looks like a variable, so make sure it exists locally
            if 'valid_keys' in globals():
                valid_keys = globals()['valid_keys']
            instructions_small.reset()
            # store start times for test
            test.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
            test.tStart = globalClock.getTime(format='float')
            test.status = STARTED
            thisExp.addData('test.started', test.tStart)
            test.maxDuration = None
            # keep track of which components have finished
            testComponents = test.components
            for thisComponent in test.components:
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
            
            # --- Run Routine "test" ---
            thisExp.currentRoutine = test
            test.forceEnded = routineForceEnded = not continueRoutine
            while continueRoutine:
                # if trial has changed, end Routine now
                if hasattr(thisTest_loop, 'status') and thisTest_loop.status == STOPPING:
                    continueRoutine = False
                # get current time
                t = routineTimer.getTime()
                tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                # update/draw components on each frame
                
                # *test_text* updates
                
                # if test_text is starting this frame...
                if test_text.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    test_text.frameNStart = frameN  # exact frame index
                    test_text.tStart = t  # local t and not account for scr refresh
                    test_text.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(test_text, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'test_text.started')
                    # update status
                    test_text.status = STARTED
                    test_text.setAutoDraw(True)
                
                # if test_text is active this frame...
                if test_text.status == STARTED:
                    # update params
                    test_text.setText(word
                    , log=False)
                
                # *key_resp_test* updates
                waitOnFlip = False
                
                # if key_resp_test is starting this frame...
                if key_resp_test.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    key_resp_test.frameNStart = frameN  # exact frame index
                    key_resp_test.tStart = t  # local t and not account for scr refresh
                    key_resp_test.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(key_resp_test, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'key_resp_test.started')
                    # update status
                    key_resp_test.status = STARTED
                    # allowed keys looks like a variable named `valid_keys`
                    if not type(valid_keys) in [list, tuple, np.ndarray]:
                        if not isinstance(valid_keys, str):
                            valid_keys = str(valid_keys)
                        elif not ',' in valid_keys:
                            valid_keys = (valid_keys,)
                        else:
                            valid_keys = eval(valid_keys)
                    # keyboard checking is just starting
                    waitOnFlip = True
                    win.callOnFlip(key_resp_test.clock.reset)  # t=0 on next screen flip
                    win.callOnFlip(key_resp_test.clearEvents, eventType='keyboard')  # clear events on next screen flip
                if key_resp_test.status == STARTED and not waitOnFlip:
                    theseKeys = key_resp_test.getKeys(keyList=list(valid_keys), ignoreKeys=["escape"], waitRelease=False)
                    _key_resp_test_allKeys.extend(theseKeys)
                    if len(_key_resp_test_allKeys):
                        key_resp_test.keys = _key_resp_test_allKeys[-1].name  # just the last key pressed
                        key_resp_test.rt = _key_resp_test_allKeys[-1].rt
                        key_resp_test.duration = _key_resp_test_allKeys[-1].duration
                        # a response ends the routine
                        continueRoutine = False
                
                # *instructions_small* updates
                
                # if instructions_small is starting this frame...
                if instructions_small.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                    # keep track of start time/frame for later
                    instructions_small.frameNStart = frameN  # exact frame index
                    instructions_small.tStart = t  # local t and not account for scr refresh
                    instructions_small.tStartRefresh = tThisFlipGlobal  # on global time
                    win.timeOnFlip(instructions_small, 'tStartRefresh')  # time at next scr refresh
                    # add timestamp to datafile
                    thisExp.timestampOnFlip(win, 'instructions_small.started')
                    # update status
                    instructions_small.status = STARTED
                    instructions_small.setAutoDraw(True)
                
                # if instructions_small is active this frame...
                if instructions_small.status == STARTED:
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
                        currentRoutine=test,
                    )
                    # skip the frame we paused on
                    continue
                
                # has a Component requested the Routine to end?
                if not continueRoutine:
                    test.forceEnded = routineForceEnded = True
                # has the Routine been forcibly ended?
                if test.forceEnded or routineForceEnded:
                    break
                # has every Component finished?
                continueRoutine = False
                for thisComponent in test.components:
                    if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                        continueRoutine = True
                        break  # at least one component has not yet finished
                
                # refresh the screen
                if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                    win.flip()
            
            # --- Ending Routine "test" ---
            for thisComponent in test.components:
                if hasattr(thisComponent, "setAutoDraw"):
                    thisComponent.setAutoDraw(False)
            # store stop times for test
            test.tStop = globalClock.getTime(format='float')
            test.tStopRefresh = tThisFlipGlobal
            thisExp.addData('test.stopped', test.tStop)
            # Run 'End Routine' code from test_code
            rt=key_resp_test.rt
            resp=key_resp_test.keys
            
            
            i=w_perblock*(block_loop.thisN-1)+test_loop.thisN
            #print((i,response_type[resp],correct_list[i],rt))
            if block_loop.thisN:
                data_array[i]=(w_order[i],response_type[resp],correct_list[i],rt)
            # check responses
            if key_resp_test.keys in ['', [], None]:  # No response was made
                key_resp_test.keys = None
            test_loop.addData('key_resp_test.keys',key_resp_test.keys)
            if key_resp_test.keys != None:  # we had a response
                test_loop.addData('key_resp_test.rt', key_resp_test.rt)
                test_loop.addData('key_resp_test.duration', key_resp_test.duration)
            # the Routine "test" was not non-slip safe, so reset the non-slip timer
            routineTimer.reset()
            
            # set up handler to look after randomisation of conditions etc
            result_loop = data.TrialHandler2(
                name='result_loop',
                nReps=doResponse, 
                method='sequential', 
                extraInfo=expInfo, 
                originPath=-1, 
                trialList=[None], 
                seed=None, 
                isTrials=True, 
            )
            thisExp.addLoop(result_loop)  # add the loop to the experiment
            thisResult_loop = result_loop.trialList[0]  # so we can initialise stimuli with some values
            # abbreviate parameter names if possible (e.g. rgb = thisResult_loop.rgb)
            if thisResult_loop != None:
                for paramName in thisResult_loop:
                    globals()[paramName] = thisResult_loop[paramName]
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            
            for thisResult_loop in result_loop:
                result_loop.status = STARTED
                if hasattr(thisResult_loop, 'status'):
                    thisResult_loop.status = STARTED
                currentLoop = result_loop
                thisExp.timestampOnFlip(win, 'thisRow.t', format=globalClock.format)
                if thisSession is not None:
                    # if running in a Session with a Liaison client, send data up to now
                    thisSession.sendExperimentData()
                # abbreviate parameter names if possible (e.g. rgb = thisResult_loop.rgb)
                if thisResult_loop != None:
                    for paramName in thisResult_loop:
                        globals()[paramName] = thisResult_loop[paramName]
                
                # --- Prepare to start Routine "result" ---
                # create an object to store info about Routine result
                result = data.Routine(
                    name='result',
                    components=[result_textbox],
                )
                result.status = NOT_STARTED
                continueRoutine = True
                # update component parameters for each repeat
                # Run 'Begin Routine' code from result_code
                
                
                if block_loop.thisN==0:
                    isCorrect=pw_order[test_loop.thisN]<5
                else:
                    i=(block_loop.thisN-1)*w_perblock+test_loop.thisN
                    isCorrect=correct_list[i]
                if isCorrect:
                    result_text='It did appear previously.'
                else:
                    result_text='It did not appear previously.'
                    
                result_text+='\n\n The screen will refresh momentarily.'
                result_textbox.reset()
                result_textbox.setText(result_text
                )
                # store start times for result
                result.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
                result.tStart = globalClock.getTime(format='float')
                result.status = STARTED
                thisExp.addData('result.started', result.tStart)
                result.maxDuration = None
                # keep track of which components have finished
                resultComponents = result.components
                for thisComponent in result.components:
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
                
                # --- Run Routine "result" ---
                thisExp.currentRoutine = result
                result.forceEnded = routineForceEnded = not continueRoutine
                while continueRoutine:
                    # if trial has changed, end Routine now
                    if hasattr(thisResult_loop, 'status') and thisResult_loop.status == STOPPING:
                        continueRoutine = False
                    # get current time
                    t = routineTimer.getTime()
                    tThisFlip = win.getFutureFlipTime(clock=routineTimer)
                    tThisFlipGlobal = win.getFutureFlipTime(clock=None)
                    frameN = frameN + 1  # number of completed frames (so 0 is the first frame)
                    # update/draw components on each frame
                    
                    # *result_textbox* updates
                    
                    # if result_textbox is starting this frame...
                    if result_textbox.status == NOT_STARTED and tThisFlip >= 0.0-frameTolerance:
                        # keep track of start time/frame for later
                        result_textbox.frameNStart = frameN  # exact frame index
                        result_textbox.tStart = t  # local t and not account for scr refresh
                        result_textbox.tStartRefresh = tThisFlipGlobal  # on global time
                        win.timeOnFlip(result_textbox, 'tStartRefresh')  # time at next scr refresh
                        # add timestamp to datafile
                        thisExp.timestampOnFlip(win, 'result_textbox.started')
                        # update status
                        result_textbox.status = STARTED
                        result_textbox.setAutoDraw(True)
                    
                    # if result_textbox is active this frame...
                    if result_textbox.status == STARTED:
                        # update params
                        pass
                    
                    # if result_textbox is stopping this frame...
                    if result_textbox.status == STARTED:
                        # is it time to stop? (based on global clock, using actual start)
                        if tThisFlipGlobal > result_textbox.tStartRefresh + encode_time-frameTolerance:
                            # keep track of stop time/frame for later
                            result_textbox.tStop = t  # not accounting for scr refresh
                            result_textbox.tStopRefresh = tThisFlipGlobal  # on global time
                            result_textbox.frameNStop = frameN  # exact frame index
                            # add timestamp to datafile
                            thisExp.timestampOnFlip(win, 'result_textbox.stopped')
                            # update status
                            result_textbox.status = FINISHED
                            result_textbox.setAutoDraw(False)
                    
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
                            currentRoutine=result,
                        )
                        # skip the frame we paused on
                        continue
                    
                    # has a Component requested the Routine to end?
                    if not continueRoutine:
                        result.forceEnded = routineForceEnded = True
                    # has the Routine been forcibly ended?
                    if result.forceEnded or routineForceEnded:
                        break
                    # has every Component finished?
                    continueRoutine = False
                    for thisComponent in result.components:
                        if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                            continueRoutine = True
                            break  # at least one component has not yet finished
                    
                    # refresh the screen
                    if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
                        win.flip()
                
                # --- Ending Routine "result" ---
                for thisComponent in result.components:
                    if hasattr(thisComponent, "setAutoDraw"):
                        thisComponent.setAutoDraw(False)
                # store stop times for result
                result.tStop = globalClock.getTime(format='float')
                result.tStopRefresh = tThisFlipGlobal
                thisExp.addData('result.stopped', result.tStop)
                # the Routine "result" was not non-slip safe, so reset the non-slip timer
                routineTimer.reset()
                # mark thisResult_loop as finished
                if hasattr(thisResult_loop, 'status'):
                    thisResult_loop.status = FINISHED
                # if awaiting a pause, pause now
                if result_loop.status == PAUSED:
                    thisExp.status = PAUSED
                    pauseExperiment(
                        thisExp=thisExp, 
                        win=win, 
                        timers=[globalClock], 
                    )
                    # once done pausing, restore running status
                    result_loop.status = STARTED
                thisExp.nextEntry()
                
            # completed doResponse repeats of 'result_loop'
            result_loop.status = FINISHED
            
            if thisSession is not None:
                # if running in a Session with a Liaison client, send data up to now
                thisSession.sendExperimentData()
            # mark thisTest_loop as finished
            if hasattr(thisTest_loop, 'status'):
                thisTest_loop.status = FINISHED
            # if awaiting a pause, pause now
            if test_loop.status == PAUSED:
                thisExp.status = PAUSED
                pauseExperiment(
                    thisExp=thisExp, 
                    win=win, 
                    timers=[globalClock], 
                )
                # once done pausing, restore running status
                test_loop.status = STARTED
            thisExp.nextEntry()
            
        # completed n_repeats repeats of 'test_loop'
        test_loop.status = FINISHED
        
        if thisSession is not None:
            # if running in a Session with a Liaison client, send data up to now
            thisSession.sendExperimentData()
        # mark thisBlock_loop as finished
        if hasattr(thisBlock_loop, 'status'):
            thisBlock_loop.status = FINISHED
        # if awaiting a pause, pause now
        if block_loop.status == PAUSED:
            thisExp.status = PAUSED
            pauseExperiment(
                thisExp=thisExp, 
                win=win, 
                timers=[globalClock], 
            )
            # once done pausing, restore running status
            block_loop.status = STARTED
    # completed n_blocks+1 repeats of 'block_loop'
    block_loop.status = FINISHED
    
    
    # --- Prepare to start Routine "write_data" ---
    # create an object to store info about Routine write_data
    write_data = data.Routine(
        name='write_data',
        components=[],
    )
    write_data.status = NOT_STARTED
    continueRoutine = True
    # update component parameters for each repeat
    # Run 'Begin Routine' code from write_data_code
    data_df=pd.DataFrame(data_array,columns=["trial number", "resp","correct","rt"])
    
    participant='participant'
    output_filename=f'data/Condition {condition}-{expInfo[participant]}-responses.csv'
    data_df.to_csv(output_filename)
    
    hits,n_signal=np.array([0,0,0]),0
    false_positives,n_noise=np.array([0,0,0]),0
    
    for row in data_df.to_dict(orient="records"):
        resp=row['resp']
        if row['correct']:
            n_signal+=1
            if resp>1:
                hits[0:resp-1]+=1
                
        else:
            n_noise+=1
            if resp>1:
                false_positives[0:resp-1]+=1
                
    #print(hits, false_positives)
    #print(n_signal,n_noise)
    h=hits/float(n_signal)
    f=false_positives/float(n_noise)
    Zh=np.array([NormalDist().inv_cdf(x) for x in h])
    Zf=np.array([NormalDist().inv_cdf(x) for x in f])
    d_prime=Zh-Zf
    
    h=[str(_) for _ in h]
    f=[str(_) for _ in f]
    Zh=[str(_) for _ in Zh]
    Zf=[str(_) for _ in Zf]
    d_prime=[str(_) for _ in d_prime]
    
    h=','.join(h)
    f=','.join(f)
    Zh=','.join(Zh)
    Zf=','.join(Zf)
    d_prime=','.join(d_prime)
    
    output_filename=f'data/Condition {condition}-{expInfo[participant]}-computations.csv'
    
    with open(output_filename, "w") as file:
        print(',1/2-4,1-2/3-4,1-3/4',file=file)
        print(f'h,{h}', file=file)
        print(f'f,{f}', file=file)
        print(f'Zh,{Zh}', file=file)
        print(f'Zf,{Zf}', file=file)
        print(f'd\',{d_prime}', file=file)
    # store start times for write_data
    write_data.tStartRefresh = win.getFutureFlipTime(clock=globalClock)
    write_data.tStart = globalClock.getTime(format='float')
    write_data.status = STARTED
    thisExp.addData('write_data.started', write_data.tStart)
    write_data.maxDuration = None
    # keep track of which components have finished
    write_dataComponents = write_data.components
    for thisComponent in write_data.components:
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
    
    # --- Run Routine "write_data" ---
    thisExp.currentRoutine = write_data
    write_data.forceEnded = routineForceEnded = not continueRoutine
    while continueRoutine:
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
                currentRoutine=write_data,
            )
            # skip the frame we paused on
            continue
        
        # has a Component requested the Routine to end?
        if not continueRoutine:
            write_data.forceEnded = routineForceEnded = True
        # has the Routine been forcibly ended?
        if write_data.forceEnded or routineForceEnded:
            break
        # has every Component finished?
        continueRoutine = False
        for thisComponent in write_data.components:
            if hasattr(thisComponent, "status") and thisComponent.status != FINISHED:
                continueRoutine = True
                break  # at least one component has not yet finished
        
        # refresh the screen
        if continueRoutine:  # don't flip if this routine is over or we'll get a blank screen
            win.flip()
    
    # --- Ending Routine "write_data" ---
    for thisComponent in write_data.components:
        if hasattr(thisComponent, "setAutoDraw"):
            thisComponent.setAutoDraw(False)
    # store stop times for write_data
    write_data.tStop = globalClock.getTime(format='float')
    write_data.tStopRefresh = tThisFlipGlobal
    thisExp.addData('write_data.stopped', write_data.tStop)
    thisExp.nextEntry()
    # the Routine "write_data" was not non-slip safe, so reset the non-slip timer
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
    thisExp.saveAsWideText(filename + '.csv', delim='auto')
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

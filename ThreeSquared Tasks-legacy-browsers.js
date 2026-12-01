/*************************** 
 * Threesquared Tasks *
 ***************************/


// store info about the experiment session:
let expName = 'ThreeSquared Tasks';  // from the Builder filename that created this script
let expInfo = {
    'ID': '0000',
    'Session Number': '0',
};
let PILOTING = util.getUrlParameters().has('__pilotToken');

// Start code blocks for 'Before Experiment'
// Translating...
// init psychoJS:
const psychoJS = new PsychoJS({
  debug: true
});

// open window:
psychoJS.openWindow({
  fullscr: true,
  color: new util.Color([0,0,0]),
  units: 'height',
  waitBlanking: true,
  backgroundImage: '',
  backgroundFit: 'none',
});
// schedule the experiment:
psychoJS.schedule(psychoJS.gui.DlgFromDict({
  dictionary: expInfo,
  title: expName
}));

const flowScheduler = new Scheduler(psychoJS);
const dialogCancelScheduler = new Scheduler(psychoJS);
psychoJS.scheduleCondition(function() { return (psychoJS.gui.dialogComponent.button === 'OK'); },flowScheduler, dialogCancelScheduler);

// flowScheduler gets run if the participants presses OK
flowScheduler.add(updateInfo); // add timeStamp
flowScheduler.add(experimentInit);
flowScheduler.add(welcomeRoutineBegin());
flowScheduler.add(welcomeRoutineEachFrame());
flowScheduler.add(welcomeRoutineEnd());
flowScheduler.add(prac_instructions_StroopRoutineBegin());
flowScheduler.add(prac_instructions_StroopRoutineEachFrame());
flowScheduler.add(prac_instructions_StroopRoutineEnd());
const prac_repeat_StroopLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(prac_repeat_StroopLoopBegin(prac_repeat_StroopLoopScheduler));
flowScheduler.add(prac_repeat_StroopLoopScheduler);
flowScheduler.add(prac_repeat_StroopLoopEnd);









flowScheduler.add(prac_passed_StroopRoutineBegin());
flowScheduler.add(prac_passed_StroopRoutineEachFrame());
flowScheduler.add(prac_passed_StroopRoutineEnd());
flowScheduler.add(crit_countdown_StroopRoutineBegin());
flowScheduler.add(crit_countdown_StroopRoutineEachFrame());
flowScheduler.add(crit_countdown_StroopRoutineEnd());
const critical_loop_StroopLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(critical_loop_StroopLoopBegin(critical_loop_StroopLoopScheduler));
flowScheduler.add(critical_loop_StroopLoopScheduler);
flowScheduler.add(critical_loop_StroopLoopEnd);



flowScheduler.add(finished_StroopRoutineBegin());
flowScheduler.add(finished_StroopRoutineEachFrame());
flowScheduler.add(finished_StroopRoutineEnd());
flowScheduler.add(prac_instructions_FlankerRoutineBegin());
flowScheduler.add(prac_instructions_FlankerRoutineEachFrame());
flowScheduler.add(prac_instructions_FlankerRoutineEnd());
const prac_repeat_FlankerLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(prac_repeat_FlankerLoopBegin(prac_repeat_FlankerLoopScheduler));
flowScheduler.add(prac_repeat_FlankerLoopScheduler);
flowScheduler.add(prac_repeat_FlankerLoopEnd);









flowScheduler.add(prac_passed_FlankerRoutineBegin());
flowScheduler.add(prac_passed_FlankerRoutineEachFrame());
flowScheduler.add(prac_passed_FlankerRoutineEnd());
flowScheduler.add(crit_countdown_FlankerRoutineBegin());
flowScheduler.add(crit_countdown_FlankerRoutineEachFrame());
flowScheduler.add(crit_countdown_FlankerRoutineEnd());
const critical_loop_FlankerLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(critical_loop_FlankerLoopBegin(critical_loop_FlankerLoopScheduler));
flowScheduler.add(critical_loop_FlankerLoopScheduler);
flowScheduler.add(critical_loop_FlankerLoopEnd);



flowScheduler.add(finished_FlankerRoutineBegin());
flowScheduler.add(finished_FlankerRoutineEachFrame());
flowScheduler.add(finished_FlankerRoutineEnd());
flowScheduler.add(prac_instructions_SimonRoutineBegin());
flowScheduler.add(prac_instructions_SimonRoutineEachFrame());
flowScheduler.add(prac_instructions_SimonRoutineEnd());
const prac_repeat_SimonLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(prac_repeat_SimonLoopBegin(prac_repeat_SimonLoopScheduler));
flowScheduler.add(prac_repeat_SimonLoopScheduler);
flowScheduler.add(prac_repeat_SimonLoopEnd);









flowScheduler.add(prac_passed_SimonRoutineBegin());
flowScheduler.add(prac_passed_SimonRoutineEachFrame());
flowScheduler.add(prac_passed_SimonRoutineEnd());
flowScheduler.add(crit_countdown_SimonRoutineBegin());
flowScheduler.add(crit_countdown_SimonRoutineEachFrame());
flowScheduler.add(crit_countdown_SimonRoutineEnd());
const critical_loop_SimonLoopScheduler = new Scheduler(psychoJS);
flowScheduler.add(critical_loop_SimonLoopBegin(critical_loop_SimonLoopScheduler));
flowScheduler.add(critical_loop_SimonLoopScheduler);
flowScheduler.add(critical_loop_SimonLoopEnd);



flowScheduler.add(finished_SimonRoutineBegin());
flowScheduler.add(finished_SimonRoutineEachFrame());
flowScheduler.add(finished_SimonRoutineEnd());
flowScheduler.add(quitPsychoJS, 'Thank you for your patience. You may close the task.', true);

// quit if user presses Cancel in dialog box:
dialogCancelScheduler.add(quitPsychoJS, 'Thank you for your patience. You may close the task.', false);

psychoJS.start({
  expName: expName,
  expInfo: expInfo,
  resources: [
    // resources:
    {'name': 'stim/stim_sheet_Stroop.xlsx', 'path': 'stim/stim_sheet_Stroop.xlsx'},
    {'name': 'stim/TextBlue_ColorBlue.png', 'path': 'stim/TextBlue_ColorBlue.png'},
    {'name': 'stim/TextRed_ColorRed.png', 'path': 'stim/TextRed_ColorRed.png'},
    {'name': 'stim/Correct.png', 'path': 'stim/Correct.png'},
    {'name': 'stim/Incorrect.png', 'path': 'stim/Incorrect.png'},
    {'name': 'stim/TextBlue_ColorRed.png', 'path': 'stim/TextBlue_ColorRed.png'},
    {'name': 'stim/TextRed_ColorBlue.png', 'path': 'stim/TextRed_ColorBlue.png'},
    {'name': 'stim/stim_sheet_Stroop.xlsx', 'path': 'stim/stim_sheet_Stroop.xlsx'},
    {'name': 'stim/TextBlue_ColorBlue.png', 'path': 'stim/TextBlue_ColorBlue.png'},
    {'name': 'stim/TextRed_ColorRed.png', 'path': 'stim/TextRed_ColorRed.png'},
    {'name': 'stim/Correct.png', 'path': 'stim/Correct.png'},
    {'name': 'stim/Incorrect.png', 'path': 'stim/Incorrect.png'},
    {'name': 'stim/TextBlue_ColorRed.png', 'path': 'stim/TextBlue_ColorRed.png'},
    {'name': 'stim/TextRed_ColorBlue.png', 'path': 'stim/TextRed_ColorBlue.png'},
    {'name': 'stim/stim_sheet_Flanker.xlsx', 'path': 'stim/stim_sheet_Flanker.xlsx'},
    {'name': 'stim/FlankerRight_CenterRight.png', 'path': 'stim/FlankerRight_CenterRight.png'},
    {'name': 'stim/FlankerLeft_CenterLeft.png', 'path': 'stim/FlankerLeft_CenterLeft.png'},
    {'name': 'stim/Correct.png', 'path': 'stim/Correct.png'},
    {'name': 'stim/Incorrect.png', 'path': 'stim/Incorrect.png'},
    {'name': 'stim/FlankerRight_CenterLeft.png', 'path': 'stim/FlankerRight_CenterLeft.png'},
    {'name': 'stim/FlankerLeft_CenterRight.png', 'path': 'stim/FlankerLeft_CenterRight.png'},
    {'name': 'stim/stim_sheet_Flanker.xlsx', 'path': 'stim/stim_sheet_Flanker.xlsx'},
    {'name': 'stim/FlankerRight_CenterRight.png', 'path': 'stim/FlankerRight_CenterRight.png'},
    {'name': 'stim/FlankerLeft_CenterLeft.png', 'path': 'stim/FlankerLeft_CenterLeft.png'},
    {'name': 'stim/Correct.png', 'path': 'stim/Correct.png'},
    {'name': 'stim/Incorrect.png', 'path': 'stim/Incorrect.png'},
    {'name': 'stim/FlankerRight_CenterLeft.png', 'path': 'stim/FlankerRight_CenterLeft.png'},
    {'name': 'stim/FlankerLeft_CenterRight.png', 'path': 'stim/FlankerLeft_CenterRight.png'},
    {'name': 'stim/stim_sheet_Simon.xlsx', 'path': 'stim/stim_sheet_Simon.xlsx'},
    {'name': 'stim/Blank.png', 'path': 'stim/Blank.png'},
    {'name': 'stim/Right_Arrow.png', 'path': 'stim/Right_Arrow.png'},
    {'name': 'stim/Left.png', 'path': 'stim/Left.png'},
    {'name': 'stim/Right.png', 'path': 'stim/Right.png'},
    {'name': 'stim/Incorrect.png', 'path': 'stim/Incorrect.png'},
    {'name': 'stim/Correct.png', 'path': 'stim/Correct.png'},
    {'name': 'stim/Left_Arrow.png', 'path': 'stim/Left_Arrow.png'},
    {'name': 'stim/stim_sheet_Simon.xlsx', 'path': 'stim/stim_sheet_Simon.xlsx'},
    {'name': 'stim/Blank.png', 'path': 'stim/Blank.png'},
    {'name': 'stim/Right_Arrow.png', 'path': 'stim/Right_Arrow.png'},
    {'name': 'stim/Left.png', 'path': 'stim/Left.png'},
    {'name': 'stim/Right.png', 'path': 'stim/Right.png'},
    {'name': 'stim/Incorrect.png', 'path': 'stim/Incorrect.png'},
    {'name': 'stim/Correct.png', 'path': 'stim/Correct.png'},
    {'name': 'stim/Left_Arrow.png', 'path': 'stim/Left_Arrow.png'},
    {'name': 'stim/TextBlue_ColorRed.png', 'path': 'stim/TextBlue_ColorRed.png'},
    {'name': 'stim/TextRed_ColorBlue.png', 'path': 'stim/TextRed_ColorBlue.png'},
    {'name': 'stim/Incorrect.png', 'path': 'stim/Incorrect.png'},
    {'name': 'stim/Correct.png', 'path': 'stim/Correct.png'},
    {'name': 'default.png', 'path': 'https://pavlovia.org/assets/default/default.png'},
    {'name': 'stim/FlankerRight_CenterLeft.png', 'path': 'stim/FlankerRight_CenterLeft.png'},
    {'name': 'stim/FlankerLeft_CenterRight.png', 'path': 'stim/FlankerLeft_CenterRight.png'},
    {'name': 'stim/Right_Arrow.png', 'path': 'stim/Right_Arrow.png'},
    {'name': 'stim/Blank.png', 'path': 'stim/Blank.png'},
    {'name': 'stim/Right.png', 'path': 'stim/Right.png'},
    {'name': 'stim/Left.png', 'path': 'stim/Left.png'},
    {'name': 'stim/Left_Arrow.png', 'path': 'stim/Left_Arrow.png'},
    {'name': 'stim/CorrectSFX.wav', 'path': 'stim/CorrectSFX.wav'},
    {'name': 'stim/IncorrectSFX.wav', 'path': 'stim/IncorrectSFX.wav'},
  ]
});

psychoJS.experimentLogger.setLevel(core.Logger.ServerLevel.INFO);


var currentLoop;
var frameDur;
async function updateInfo() {
  currentLoop = psychoJS.experiment;  // right now there are no loops
  expInfo['date'] = util.MonotonicClock.getDateStr();  // add a simple timestamp
  expInfo['expName'] = expName;
  expInfo['psychopyVersion'] = '2026.1.3';
  expInfo['OS'] = window.navigator.platform;


  // store frame rate of monitor if we can measure it successfully
  expInfo['frameRate'] = psychoJS.window.getActualFrameRate();
  if (typeof expInfo['frameRate'] !== 'undefined')
    frameDur = 1.0 / Math.round(expInfo['frameRate']);
  else
    frameDur = 1.0 / 60.0; // couldn't get a reliable measure so guess

  // add info from the URL:
  util.addInfoFromUrl(expInfo);
  

  
  psychoJS.experiment.dataFileName = (("." + "/") + `data/${expInfo["ID"]}_${expName}_${expInfo["date"]}`);
  psychoJS.experiment.field_separator = ',';


  return Scheduler.Event.NEXT;
}


var welcomeClock;
var prac_time;
var crit_time;
var prac_MinScore;
var prac_timeLimit;
var correct_sound;
var incorrect_sound;
var trialClock;
var runningClock;
var feedback_txt;
var score_feedback;
var Trial;
var ACC;
var score;
var pass_prac;
var time_out;
var skipStroop;
var skipFlanker;
var Fully_Congruent_Correct;
var Fully_Incongruent_Correct;
var StimCongruent_RespIncongruent_Correct;
var StimIncongruent_RespCongruent_Correct;
var Fully_Congruent_Incorrect;
var Fully_Incongruent_Incorrect;
var StimCongruent_RespIncongruent_Incorrect;
var StimIncongruent_RespCongruent_Incorrect;
var PracRepeats;
var welcome_txt;
var welcome_txt2;
var begin_Stroop;
var prac_instructions_StroopClock;
var prac_instructions1_Stroop;
var prac_instructions2_Stroop;
var prac_instructions3_Stroop;
var prac_instructions4_Stroop;
var prac_instructions5_Stroop;
var prac_instructions6_Stroop;
var prac_example_stim1_Stroop;
var prac_example_resp1_Stroop;
var prac_example_resp2_Stroop;
var prac_example_feedback1_Stroop;
var prac_example_feedback2_Stroop;
var begin_prac_Stroop;
var prac_countdown_StroopClock;
var pracCount3_Stroop;
var pracCount2_Stroop;
var pracCount1_Stroop;
var pracCount_heading_Stroop;
var prac_trials_StroopClock;
var prac_stim_Stroop;
var prac_resp1_Stroop;
var prac_resp2_Stroop;
var prac_resp_Stroop;
var prac_score_heading_Stroop;
var prac_score_value_Stroop;
var prac_time_remaining1_Stroop;
var tooSlow_StroopClock;
var go_faster_Stroop;
var timeOut_score_Stroop;
var prac_time_remaining2_Stroop;
var prac_score_heading2_Stroop;
var prac_score_value2_Stroop;
var prac_feedback_StroopClock;
var prac_stim_feedback_Stroop;
var prac_resp1_feedback_Stroop;
var prac_resp2_feedback_Stroop;
var prac_feedback_text_Stroop;
var prac_feedback_text2_Stroop;
var prac_feedback1_Stroop;
var prac_feedback2_Stroop;
var prac_score_heading3_Stroop;
var prac_score_value3_Stroop;
var prac_time_remaining3_Stroop;
var pass_or_fail_StroopClock;
var prac_failed_StroopClock;
var prac_failed_instructions1_Stroop;
var prac_failed_instructions2_Stroop;
var prac_failed_instructions3_Stroop;
var prac_failed_instructions4_Stroop;
var prac_failed_instructions5_Stroop;
var prac_failed_instructions6_Stroop;
var prac_failed_stim1_Stroop;
var prac_failed_resp1_Stroop;
var prac_failed_resp2_Stroop;
var prac_failed_feedback1_Stroop;
var prac_failed_feedback2_Stroop;
var prac_failed_key_Stroop;
var prac_passed_StroopClock;
var crit_instructions1_Stroop;
var crit_instructions2_Stroop;
var crit_instructions3_Stroop;
var crit_instructions4_Stroop;
var crit_instructions5_Stroop;
var crit_instructions6_Stroop;
var crit_example_stim1_Stroop;
var crit_example_resp1_Stroop;
var crit_example_resp2_Stroop;
var crit_example_feedback1_Stroop;
var crit_example_feedback2_Stroop;
var begin_crit_Stroop;
var crit_countdown_StroopClock;
var critCount3_Stroop;
var critCount2_Stroop;
var critCount1_Stroop;
var critCount_heading_Stroop;
var crit_trials_StroopClock;
var crit_stim_image_Stroop;
var crit_resp1_image_Stroop;
var crit_resp2_image_Stroop;
var crit_resp_Stroop;
var crit_score_heading_Stroop;
var crit_score_value_Stroop;
var crit_time_remaining1_Stroop;
var crit_feedback_StroopClock;
var crit_stim_feedback_Stroop;
var crit_resp1_feedback_Stroop;
var crit_resp2_feedback_Stroop;
var crit_feedback_text1_Stroop;
var crit_feedback_text2_Stroop;
var crit_feedback1_Stroop;
var crit_feedback2_Stroop;
var crit_score_heading2_Stroop;
var crit_score_value2_Stroop;
var crit_time_remaining2_Stroop;
var finished_StroopClock;
var finished_text_Stroop;
var finished_text2_Stroop;
var final_score_Stroop;
var final_score_vlaue_Stroop;
var begin_Flanker;
var prac_instructions_FlankerClock;
var prac_instructions1_Flanker;
var prac_instructions2_Flanker;
var prac_instructions3_Flanker;
var prac_instructions4_Flanker;
var prac_instructions5_Flanker;
var prac_instructions6_Flanker;
var prac_example_stim1_Flanker;
var prac_example_resp1_Flanker;
var prac_example_resp2_Flanker;
var prac_example_feedback1_Flanker;
var prac_example_feedback2_Flanker;
var begin_prac_Flanker;
var prac_countdown_FlankerClock;
var pracCount3_Flanker;
var pracCount2_Flanker;
var pracCount1_Flanker;
var pracCount_heading_Flanker;
var prac_trials_FlankerClock;
var prac_stim_Flanker;
var prac_resp1_Flanker;
var prac_resp2_Flanker;
var prac_resp_Flanker;
var prac_score_heading_Flanker;
var prac_score_value_Flanker;
var prac_time_remaining1_Flanker;
var tooSlow_FlankerClock;
var go_faster_Flanker;
var timeOut_score_Flanker;
var prac_time_remaining2_Flanker;
var prac_score_heading2_Flanker;
var prac_score_value2_Flanker;
var prac_feedback_FlankerClock;
var prac_stim_feedback_Flanker;
var prac_resp1_feedback_Flanker;
var prac_resp2_feedback_Flanker;
var prac_feedback_text_Flanker;
var prac_feedback_text2_Flanker;
var prac_feedback1_Flanker;
var prac_feedback2_Flanker;
var prac_score_heading3_Flanker;
var prac_score_value3_Flanker;
var prac_time_remaining3_Flanker;
var pass_or_fail_FlankerClock;
var prac_failed_FlankerClock;
var prac_failed_instructions1_Flanker;
var prac_failed_instructions2_Flanker;
var prac_failed_instructions3_Flanker;
var prac_failed_instructions4_Flanker;
var prac_failed_instructions5_Flanker;
var prac_failed_instructions6_Flanker;
var prac_failed_stim1_Flanker;
var prac_failed_resp1_Flanker;
var prac_failed_resp2_Flanker;
var prac_failed_feedback1_Flanker;
var prac_failed_feedback2_Flanker;
var prac_failed_key_Flanker;
var prac_passed_FlankerClock;
var crit_instructions1_Flanker;
var crit_instructions2_Flanker;
var crit_instructions3_Flanker;
var crit_instructions4_Flanker;
var crit_instructions5_Flanker;
var crit_instructions6_Flanker;
var crit_example_stim1_Flanker;
var crit_example_resp1_Flanker;
var crit_example_resp2_Flanker;
var crit_example_feedback1_Flanker;
var crit_example_feedback2_Flanker;
var begin_crit_Flanker;
var crit_countdown_FlankerClock;
var critCount3_Flanker;
var critCount2_Flanker;
var critCount1_Flanker;
var critCount_heading_Flanker;
var crit_trials_FlankerClock;
var crit_stim_image_Flanker;
var crit_resp1_image_Flanker;
var crit_resp2_image_Flanker;
var crit_resp_Flanker;
var crit_score_heading_Flanker;
var crit_score_value_Flanker;
var crit_time_remaining1_Flanker;
var crit_feedback_FlankerClock;
var crit_stim_feedback_Flanker;
var crit_resp1_feedback_Flanker;
var crit_resp2_feedback_Flanker;
var crit_feedback_text1_Flanker;
var crit_feedback_text2_Flanker;
var crit_feedback1_Flanker;
var crit_feedback2_Flanker;
var crit_score_heading2_Flanker;
var crit_score_value2_Flanker;
var crit_time_remaining2_Flanker;
var finished_FlankerClock;
var finished_text_Flanker;
var finished_text2_Flanker;
var final_score_Flanker;
var final_score_vlaue_Flanker;
var begin_Simon;
var prac_instructions_SimonClock;
var prac_instructions1_Simon;
var prac_instructions2_Simon;
var prac_instructions3_Simon;
var prac_instructions4_Simon;
var prac_example_stim1_Simon;
var prac_example_stim2_Simon;
var prac_example_resp1_Simon;
var prac_example_resp2_Simon;
var prac_example_feedback1_Simon;
var prac_example_feedback2_Simon;
var begin_prac_Simon;
var prac_countdown_SimonClock;
var pracCount3_Simon;
var pracCount2_Simon;
var pracCount1_Simon;
var pracCount_heading_Simon;
var prac_trials_SimonClock;
var prac_stim1_Simon;
var prac_stim2_Simon;
var prac_resp1_Simon;
var prac_resp2_Simon;
var prac_resp_Simon;
var prac_score_heading_Simon;
var prac_score_value_Simon;
var prac_time_remaining1_Simon;
var tooSlow_SimonClock;
var go_faster_Simon;
var timeOut_score_Simon;
var prac_time_remaining2_Simon;
var prac_score_heading2_Simon;
var prac_score_value2_Simon;
var prac_feedback_SimonClock;
var prac_stim1_feedback_Simon;
var prac_stim2_feedback_Simon;
var prac_resp1_feedback_Simon;
var prac_resp2_feedback_Simon;
var prac_feedback_text_Simon;
var prac_feedback_text2_Simon;
var prac_feedback1_Simon;
var prac_feedback2_Simon;
var prac_score_heading3_Simon;
var prac_score_value3_Simon;
var prac_time_remaining3_Simon;
var pass_or_fail_SimonClock;
var prac_failed_SimonClock;
var prac_failed_instructions1_Simon;
var prac_failed_instructions2_Simon;
var prac_failed_instructions3_Simon;
var prac_failed_instructions4_Simon;
var prac_failed_stim1_Simon;
var prac_failed_stim2_Simon;
var prac_failed_resp1_Simon;
var prac_failed_resp2_Simon;
var prac_failed_feedback1_Simon;
var prac_failed_feedback2_Simon;
var prac_failed_key_Simon;
var prac_passed_SimonClock;
var crit_instructions1_Simon;
var crit_instructions2_Simon;
var crit_instructions3_Simon;
var crit_instructions4_Simon;
var crit_example_stim1_Simon;
var crit_example_stim2_Simon;
var crit_example_resp1_Simon;
var crit_example_resp2_Simon;
var crit_example_feedback1_Simon;
var crit_example_feedback2_Simon;
var begin_crit_Simon;
var crit_countdown_SimonClock;
var critCount3_Simon;
var critCount2_Simon;
var critCount1_Simon;
var critCount_heading_Simon;
var crit_trials_SimonClock;
var crit_stim1_Simon;
var crit_stim2_Simon;
var crit_resp1_Simon;
var crit_resp2_Simon;
var crit_resp_Simon;
var crit_score_heading_Simon;
var crit_score_value_Simon;
var crit_time_remaining1_Simon;
var crit_feedback_SimonClock;
var crit_stim1_feedback_Simon;
var crit_stim2_feedback_Simon;
var crit_resp1_feedback_Simon;
var crit_resp2_feedback_Simon;
var crit_feedback_text_Simon;
var crit_feedback_text2_Simon;
var crit_feedback1_Simon;
var crit_feedback2_Simon;
var crit_score_heading2_Simon;
var crit_score_value2_Simon;
var crit_time_remaining2_Simon;
var finished_SimonClock;
var finished_text_Simon;
var finished_text2_Simon;
var final_score_Simon;
var final_score_vlaue_Simon;
var globalClock;
var routineTimer;
async function experimentInit() {
  // Initialize components for Routine "welcome"
  welcomeClock = new util.Clock();
  // Run 'Begin Experiment' code from set_variables
  // Customizable settings
  prac_time = 30;
  crit_time = 120;
  prac_MinScore = 5;
  prac_timeLimit = 4;
  
  // Load SFX
  correct_sound = new sound.Sound({win: psychoJS.window, value:'stim/CorrectSFX.wav'});
  incorrect_sound = new sound.Sound({win: psychoJS.window, value:'stim/IncorrectSFX.wav'});
  
  
  // Load clocks
  trialClock = new util.Clock();
  runningClock = new util.Clock();
  
  
  // Reset variables
  feedback_txt = "000";
  score_feedback = "000";
  Trial = 0
  ACC = 0;
  score = 0;
  pass_prac = 0;
  time_out = 0;
  skipStroop = false;
  skipFlanker = false;
  
  Fully_Congruent_Correct = 0;
  Fully_Incongruent_Correct = 0;
  StimCongruent_RespIncongruent_Correct = 0;
  StimIncongruent_RespCongruent_Correct = 0;
  
  Fully_Congruent_Incorrect = 0;
  Fully_Incongruent_Incorrect = 0;
  StimCongruent_RespIncongruent_Incorrect = 0;
  StimIncongruent_RespCongruent_Incorrect = 0;
  
  PracRepeats = 0
  welcome_txt = new visual.TextStim({
    win: psychoJS.window,
    name: 'welcome_txt',
    text: 'Welcome to the task!',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.2], draggable: false, height: 0.08,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  welcome_txt2 = new visual.TextStim({
    win: psychoJS.window,
    name: 'welcome_txt2',
    text: 'You will complete three games.\nEach game is about 3 minutes long.\nPress the Spacebar to view the instructions for the first game.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  begin_Stroop = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "prac_instructions_Stroop"
  prac_instructions_StroopClock = new util.Clock();
  // Translating...
  prac_instructions1_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions1_Stroop',
    text: 'Look at the color of the top word. Select the text that says that color from the two options below. You will start with 30 seconds of practice trials. A minimum score of 5 is needed to unlock the critical trials. Try to respond quickly. You will see GO FASTER if you do not respond fast enough.\nPress the Spacebar to begin the practice trials.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.285], draggable: false, height: 0.035,  wrapWidth: 1.35, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  prac_instructions2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions2_Stroop',
    text: 'To select this option,\npress Q',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  prac_instructions3_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions3_Stroop',
    text: 'To select this option,\npress P',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  prac_instructions4_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions4_Stroop',
    text: 'Text says blue',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.12)], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  prac_instructions5_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions5_Stroop',
    text: 'Text says red',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.12)], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  prac_instructions6_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions6_Stroop',
    text: 'Color is red',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.1], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  prac_example_stim1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_stim1_Stroop', units : undefined, 
    image : 'stim/TextBlue_ColorRed.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, (- 0.03)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  prac_example_resp1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_resp1_Stroop', units : undefined, 
    image : 'stim/TextBlue_ColorRed.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  prac_example_resp2_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_resp2_Stroop', units : undefined, 
    image : 'stim/TextRed_ColorBlue.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -9.0 
  });
  prac_example_feedback1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_feedback1_Stroop', units : undefined, 
    image : 'stim/Incorrect.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -10.0 
  });
  prac_example_feedback2_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_feedback2_Stroop', units : undefined, 
    image : 'stim/Correct.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -11.0 
  });
  begin_prac_Stroop = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "prac_countdown_Stroop"
  prac_countdown_StroopClock = new util.Clock();
  pracCount3_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount3_Stroop',
    text: '3',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  pracCount2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount2_Stroop',
    text: '2',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  pracCount1_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount1_Stroop',
    text: '1',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  pracCount_heading_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount_heading_Stroop',
    text: 'Practice Trials',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.35], draggable: false, height: 0.06,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  // Initialize components for Routine "prac_trials_Stroop"
  prac_trials_StroopClock = new util.Clock();
  prac_stim_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_stim_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0.2], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  prac_resp1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp1_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  prac_resp2_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp2_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  prac_resp_Stroop = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  prac_score_heading_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_heading_Stroop',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  prac_score_value_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_value_Stroop',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -7.0 
  });
  
  prac_time_remaining1_Stroop = new visual.Progress({
      win: psychoJS.window, name: 'prac_time_remaining1_Stroop',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -8
  })
  // Initialize components for Routine "tooSlow_Stroop"
  tooSlow_StroopClock = new util.Clock();
  go_faster_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'go_faster_Stroop',
    text: 'GO FASTER',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.05], draggable: false, height: 0.07,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  timeOut_score_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'timeOut_score_Stroop',
    text: 'Score -1',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.05)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  prac_time_remaining2_Stroop = new visual.Progress({
      win: psychoJS.window, name: 'prac_time_remaining2_Stroop',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -3
  })
  prac_score_heading2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_heading2_Stroop',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  prac_score_value2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_value2_Stroop',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  // Initialize components for Routine "prac_feedback_Stroop"
  prac_feedback_StroopClock = new util.Clock();
  prac_stim_feedback_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_stim_feedback_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0.2], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  prac_resp1_feedback_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp1_feedback_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  prac_resp2_feedback_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp2_feedback_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  prac_feedback_text_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_feedback_text_Stroop',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  prac_feedback_text2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_feedback_text2_Stroop',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.1)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  prac_feedback1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_feedback1_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), 0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  prac_feedback2_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_feedback2_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, 0.0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  prac_score_heading3_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_heading3_Stroop',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -9.0 
  });
  
  prac_score_value3_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_value3_Stroop',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -10.0 
  });
  
  prac_time_remaining3_Stroop = new visual.Progress({
      win: psychoJS.window, name: 'prac_time_remaining3_Stroop',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -11
  })
  // Initialize components for Routine "pass_or_fail_Stroop"
  pass_or_fail_StroopClock = new util.Clock();
  // Initialize components for Routine "prac_failed_Stroop"
  prac_failed_StroopClock = new util.Clock();
  prac_failed_instructions1_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions1_Stroop',
    text: 'You did not reach the minimum score of 5 to unlock the critical trials. \nPlease review the instructions again.\nSee what color the top word is. Select the text that says that color from the two options below. Try to respond quickly. You will see GO FASTER if you do not respond fast enough. \nPress the Spacebar to repeat the practice trials.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.285], draggable: false, height: 0.035,  wrapWidth: 1.35, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  prac_failed_instructions2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions2_Stroop',
    text: 'To select the left option,\npress Q',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  prac_failed_instructions3_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions3_Stroop',
    text: 'To select the right option,\npress P',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  prac_failed_instructions4_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions4_Stroop',
    text: 'Text says blue',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.12)], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  prac_failed_instructions5_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions5_Stroop',
    text: 'Text says red',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.12)], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  prac_failed_instructions6_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions6_Stroop',
    text: 'Color is red',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.1], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -7.0 
  });
  
  prac_failed_stim1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_stim1_Stroop', units : undefined, 
    image : 'stim/TextBlue_ColorRed.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, (- 0.03)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  prac_failed_resp1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_resp1_Stroop', units : undefined, 
    image : 'stim/TextBlue_ColorRed.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -9.0 
  });
  prac_failed_resp2_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_resp2_Stroop', units : undefined, 
    image : 'stim/TextRed_ColorBlue.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -10.0 
  });
  prac_failed_feedback1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_feedback1_Stroop', units : undefined, 
    image : 'stim/Incorrect.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -11.0 
  });
  prac_failed_feedback2_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_feedback2_Stroop', units : undefined, 
    image : 'stim/Correct.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -12.0 
  });
  prac_failed_key_Stroop = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "prac_passed_Stroop"
  prac_passed_StroopClock = new util.Clock();
  crit_instructions1_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions1_Stroop',
    text: 'Now you are ready to begin the critical trials.\nPlease review the instructions one more time.\nYou will have 120 seconds to earn as many points as possible. Look at the color of the top word. Select the text that says that color from the two options below. \nPress the Spacebar to begin.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.3], draggable: false, height: 0.035,  wrapWidth: 1.35, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  crit_instructions2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions2_Stroop',
    text: 'To select this option,\npress Q',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  crit_instructions3_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions3_Stroop',
    text: 'To select this option,\npress P',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  crit_instructions4_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions4_Stroop',
    text: 'Text says blue',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.12)], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  crit_instructions5_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions5_Stroop',
    text: 'Text says red',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.12)], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  crit_instructions6_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions6_Stroop',
    text: 'Color is blue',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.1], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  crit_example_stim1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_stim1_Stroop', units : undefined, 
    image : 'stim/TextRed_ColorBlue.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, (- 0.03)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  crit_example_resp1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_resp1_Stroop', units : undefined, 
    image : 'stim/TextBlue_ColorRed.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  crit_example_resp2_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_resp2_Stroop', units : undefined, 
    image : 'stim/TextRed_ColorBlue.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -9.0 
  });
  crit_example_feedback1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_feedback1_Stroop', units : undefined, 
    image : 'stim/Correct.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -10.0 
  });
  crit_example_feedback2_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_feedback2_Stroop', units : undefined, 
    image : 'stim/Incorrect.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -11.0 
  });
  begin_crit_Stroop = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "crit_countdown_Stroop"
  crit_countdown_StroopClock = new util.Clock();
  critCount3_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount3_Stroop',
    text: '3',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  critCount2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount2_Stroop',
    text: '2',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  critCount1_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount1_Stroop',
    text: '1',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  critCount_heading_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount_heading_Stroop',
    text: 'Critical Trials',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.35], draggable: false, height: 0.06,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  // Initialize components for Routine "crit_trials_Stroop"
  crit_trials_StroopClock = new util.Clock();
  crit_stim_image_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_stim_image_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0.2], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  crit_resp1_image_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp1_image_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  crit_resp2_image_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp2_image_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  crit_resp_Stroop = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  crit_score_heading_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_heading_Stroop',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  crit_score_value_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_value_Stroop',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -7.0 
  });
  
  crit_time_remaining1_Stroop = new visual.Progress({
      win: psychoJS.window, name: 'crit_time_remaining1_Stroop',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -8
  })
  // Initialize components for Routine "crit_feedback_Stroop"
  crit_feedback_StroopClock = new util.Clock();
  crit_stim_feedback_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_stim_feedback_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0.2], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  crit_resp1_feedback_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp1_feedback_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  crit_resp2_feedback_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp2_feedback_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  crit_feedback_text1_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_feedback_text1_Stroop',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  crit_feedback_text2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_feedback_text2_Stroop',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.1)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  crit_feedback1_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_feedback1_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), 0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  crit_feedback2_Stroop = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_feedback2_Stroop', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, 0.0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  crit_score_heading2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_heading2_Stroop',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -9.0 
  });
  
  crit_score_value2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_value2_Stroop',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -10.0 
  });
  
  crit_time_remaining2_Stroop = new visual.Progress({
      win: psychoJS.window, name: 'crit_time_remaining2_Stroop',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -11
  })
  // Initialize components for Routine "finished_Stroop"
  finished_StroopClock = new util.Clock();
  finished_text_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'finished_text_Stroop',
    text: 'You have finished the first game!',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.25], draggable: false, height: 0.06,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  finished_text2_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'finished_text2_Stroop',
    text: 'Press the Spacebar when you are ready to continue to the next game.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.15], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  final_score_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'final_score_Stroop',
    text: 'Final Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.05], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  final_score_vlaue_Stroop = new visual.TextStim({
    win: psychoJS.window,
    name: 'final_score_vlaue_Stroop',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.02)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  begin_Flanker = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "prac_instructions_Flanker"
  prac_instructions_FlankerClock = new util.Clock();
  prac_instructions1_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions1_Flanker',
    text: 'Look at the direction the outside arrows are pointing. From the two options below, select the one that has the middle arrow pointing in that direction. You will start with 30 seconds of practice trials. A minimum score of 5 is needed to unlock the critical trials. Try to respond quickly. You will see GO FASTER if you do not respond fast enough.\nPress the Spacebar to begin the practice trials.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.29], draggable: false, height: 0.035,  wrapWidth: 1.35, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  prac_instructions2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions2_Flanker',
    text: 'To select this option,\npress Q',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  prac_instructions3_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions3_Flanker',
    text: 'To select this option,\npress P',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  prac_instructions4_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions4_Flanker',
    text: 'Center arrow pointing left',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.12)], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  prac_instructions5_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions5_Flanker',
    text: 'Center arrow pointing right',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.12)], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  prac_instructions6_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions6_Flanker',
    text: 'Outside arrows pointing right',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.1], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  prac_example_stim1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_stim1_Flanker', units : undefined, 
    image : 'stim/FlankerRight_CenterLeft.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, (- 0.03)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  prac_example_resp1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_resp1_Flanker', units : undefined, 
    image : 'stim/FlankerRight_CenterLeft.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  prac_example_resp2_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_resp2_Flanker', units : undefined, 
    image : 'stim/FlankerLeft_CenterRight.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -9.0 
  });
  prac_example_feedback1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_feedback1_Flanker', units : undefined, 
    image : 'stim/Incorrect.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -10.0 
  });
  prac_example_feedback2_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_feedback2_Flanker', units : undefined, 
    image : 'stim/Correct.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -11.0 
  });
  begin_prac_Flanker = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "prac_countdown_Flanker"
  prac_countdown_FlankerClock = new util.Clock();
  pracCount3_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount3_Flanker',
    text: '3',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  pracCount2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount2_Flanker',
    text: '2',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  pracCount1_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount1_Flanker',
    text: '1',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  pracCount_heading_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount_heading_Flanker',
    text: 'Practice Trials',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.35], draggable: false, height: 0.06,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  // Initialize components for Routine "prac_trials_Flanker"
  prac_trials_FlankerClock = new util.Clock();
  prac_stim_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_stim_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0.2], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  prac_resp1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp1_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  prac_resp2_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp2_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  prac_resp_Flanker = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  prac_score_heading_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_heading_Flanker',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  prac_score_value_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_value_Flanker',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -7.0 
  });
  
  prac_time_remaining1_Flanker = new visual.Progress({
      win: psychoJS.window, name: 'prac_time_remaining1_Flanker',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -8
  })
  // Initialize components for Routine "tooSlow_Flanker"
  tooSlow_FlankerClock = new util.Clock();
  go_faster_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'go_faster_Flanker',
    text: 'GO FASTER',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.05], draggable: false, height: 0.07,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  timeOut_score_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'timeOut_score_Flanker',
    text: 'Score -1',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.05)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  prac_time_remaining2_Flanker = new visual.Progress({
      win: psychoJS.window, name: 'prac_time_remaining2_Flanker',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -3
  })
  prac_score_heading2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_heading2_Flanker',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  prac_score_value2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_value2_Flanker',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  // Initialize components for Routine "prac_feedback_Flanker"
  prac_feedback_FlankerClock = new util.Clock();
  prac_stim_feedback_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_stim_feedback_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0.2], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  prac_resp1_feedback_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp1_feedback_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  prac_resp2_feedback_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp2_feedback_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  prac_feedback_text_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_feedback_text_Flanker',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  prac_feedback_text2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_feedback_text2_Flanker',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.1)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  prac_feedback1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_feedback1_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), 0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  prac_feedback2_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_feedback2_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, 0.0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  prac_score_heading3_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_heading3_Flanker',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -9.0 
  });
  
  prac_score_value3_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_value3_Flanker',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -10.0 
  });
  
  prac_time_remaining3_Flanker = new visual.Progress({
      win: psychoJS.window, name: 'prac_time_remaining3_Flanker',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -11
  })
  // Initialize components for Routine "pass_or_fail_Flanker"
  pass_or_fail_FlankerClock = new util.Clock();
  // Initialize components for Routine "prac_failed_Flanker"
  prac_failed_FlankerClock = new util.Clock();
  prac_failed_instructions1_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions1_Flanker',
    text: 'You did not reach the minimum score of 5 to unlock the critical trials. \nPlease review the instructions again.\nLook at the direction the outside arrows are pointing. From the two options below, select the one that has the middle arrow pointing in that direction. You will see GO FASTER if you do not respond fast enough.\nPress the Spacebar to repeat the practice trials.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.29], draggable: false, height: 0.035,  wrapWidth: 1.35, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  prac_failed_instructions2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions2_Flanker',
    text: 'To select the left option,\npress Q',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  prac_failed_instructions3_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions3_Flanker',
    text: 'To select the right option,\npress P',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  prac_failed_instructions4_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions4_Flanker',
    text: 'Center arrow pointing left',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.12)], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  prac_failed_instructions5_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions5_Flanker',
    text: 'Center arrow pointing right',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.12)], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  prac_failed_instructions6_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions6_Flanker',
    text: 'Outside arrows pointing right',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.1], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -7.0 
  });
  
  prac_failed_stim1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_stim1_Flanker', units : undefined, 
    image : 'stim/FlankerRight_CenterLeft.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, (- 0.03)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  prac_failed_resp1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_resp1_Flanker', units : undefined, 
    image : 'stim/FlankerRight_CenterLeft.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -9.0 
  });
  prac_failed_resp2_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_resp2_Flanker', units : undefined, 
    image : 'stim/FlankerLeft_CenterRight.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -10.0 
  });
  prac_failed_feedback1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_feedback1_Flanker', units : undefined, 
    image : 'stim/Incorrect.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -11.0 
  });
  prac_failed_feedback2_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_feedback2_Flanker', units : undefined, 
    image : 'stim/Correct.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -12.0 
  });
  prac_failed_key_Flanker = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "prac_passed_Flanker"
  prac_passed_FlankerClock = new util.Clock();
  crit_instructions1_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions1_Flanker',
    text: 'Now you are ready to begin the critical trials. \nPlease review the instructions one more time.\nYou will have 120 seconds to earn as many points as possible. Look at the direction the outside arrows are pointing. From the two options below, select the one that has the middle arrow pointing in that direction.  Press the Spacebar to begin.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.3], draggable: false, height: 0.035,  wrapWidth: 1.35, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  crit_instructions2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions2_Flanker',
    text: 'To select this option,\npress Q',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  crit_instructions3_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions3_Flanker',
    text: 'To select this option,\npress P',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  crit_instructions4_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions4_Flanker',
    text: 'Center arrow pointing right',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.12)], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  crit_instructions5_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions5_Flanker',
    text: 'Center arrow pointing left',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.12)], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  crit_instructions6_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions6_Flanker',
    text: 'Outside arrows pointing left',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.1], draggable: false, height: 0.035,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  crit_example_stim1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_stim1_Flanker', units : undefined, 
    image : 'stim/FlankerLeft_CenterRight.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, (- 0.03)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  crit_example_resp1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_resp1_Flanker', units : undefined, 
    image : 'stim/FlankerLeft_CenterRight.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  crit_example_resp2_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_resp2_Flanker', units : undefined, 
    image : 'stim/FlankerRight_CenterLeft.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -9.0 
  });
  crit_example_feedback1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_feedback1_Flanker', units : undefined, 
    image : 'stim/Incorrect.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -10.0 
  });
  crit_example_feedback2_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_feedback2_Flanker', units : undefined, 
    image : 'stim/Correct.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.045)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -11.0 
  });
  begin_crit_Flanker = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "crit_countdown_Flanker"
  crit_countdown_FlankerClock = new util.Clock();
  critCount3_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount3_Flanker',
    text: '3',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  critCount2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount2_Flanker',
    text: '2',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  critCount1_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount1_Flanker',
    text: '1',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  critCount_heading_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount_heading_Flanker',
    text: 'Critical Trials',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.35], draggable: false, height: 0.06,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  // Initialize components for Routine "crit_trials_Flanker"
  crit_trials_FlankerClock = new util.Clock();
  crit_stim_image_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_stim_image_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0.2], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  crit_resp1_image_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp1_image_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  crit_resp2_image_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp2_image_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  crit_resp_Flanker = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  crit_score_heading_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_heading_Flanker',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  crit_score_value_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_value_Flanker',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -7.0 
  });
  
  crit_time_remaining1_Flanker = new visual.Progress({
      win: psychoJS.window, name: 'crit_time_remaining1_Flanker',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -8
  })
  // Initialize components for Routine "crit_feedback_Flanker"
  crit_feedback_FlankerClock = new util.Clock();
  crit_stim_feedback_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_stim_feedback_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0, 0.2], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  crit_resp1_feedback_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp1_feedback_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  crit_resp2_feedback_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp2_feedback_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  crit_feedback_text1_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_feedback_text1_Flanker',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -5.0 
  });
  
  crit_feedback_text2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_feedback_text2_Flanker',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.1)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  crit_feedback1_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_feedback1_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), 0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  crit_feedback2_Flanker = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_feedback2_Flanker', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, 0.0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  crit_score_heading2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_heading2_Flanker',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -9.0 
  });
  
  crit_score_value2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_value2_Flanker',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -10.0 
  });
  
  crit_time_remaining2_Flanker = new visual.Progress({
      win: psychoJS.window, name: 'crit_time_remaining2_Flanker',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -11
  })
  // Initialize components for Routine "finished_Flanker"
  finished_FlankerClock = new util.Clock();
  finished_text_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'finished_text_Flanker',
    text: 'You have finished the second game!',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.25], draggable: false, height: 0.06,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  finished_text2_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'finished_text2_Flanker',
    text: 'Press the Spacebar when you are ready to continue to the next game.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.15], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  final_score_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'final_score_Flanker',
    text: 'Final Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.05], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  final_score_vlaue_Flanker = new visual.TextStim({
    win: psychoJS.window,
    name: 'final_score_vlaue_Flanker',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.02)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  begin_Simon = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "prac_instructions_Simon"
  prac_instructions_SimonClock = new util.Clock();
  prac_instructions1_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions1_Simon',
    text: 'An arrow will appear on the left or right side of the screen. From the two options below, select the one that says which direction the arrow is pointing. You will start with 30 seconds of practice trials. A minimum score of 5 is needed to unlock the critical trials. Try to respond quickly. You will see GO FASTER if you do not respond fast enough.\nPress the Spacebar to begin the practice trials.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.29], draggable: false, height: 0.035,  wrapWidth: 1.35, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  prac_instructions2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions2_Simon',
    text: 'To select this option,\npress Q',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  prac_instructions3_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions3_Simon',
    text: 'To select this option,\npress P',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  prac_instructions4_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_instructions4_Simon',
    text: 'Arrow pointing\nright',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.7), 0.14], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  prac_example_stim1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_stim1_Simon', units : undefined, 
    image : 'stim/Right_Arrow.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.7), 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  prac_example_stim2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_stim2_Simon', units : undefined, 
    image : 'stim/Blank.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.7, 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -5.0 
  });
  prac_example_resp1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_resp1_Simon', units : undefined, 
    image : 'stim/Right.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -6.0 
  });
  prac_example_resp2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_resp2_Simon', units : undefined, 
    image : 'stim/Left.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  prac_example_feedback1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_feedback1_Simon', units : undefined, 
    image : 'stim/Correct.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.07)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  prac_example_feedback2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_example_feedback2_Simon', units : undefined, 
    image : 'stim/Incorrect.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.07)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -9.0 
  });
  begin_prac_Simon = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "prac_countdown_Simon"
  prac_countdown_SimonClock = new util.Clock();
  pracCount3_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount3_Simon',
    text: '3',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  pracCount2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount2_Simon',
    text: '2',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  pracCount1_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount1_Simon',
    text: '1',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  pracCount_heading_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'pracCount_heading_Simon',
    text: 'Practice Trials',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.35], draggable: false, height: 0.06,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  // Initialize components for Routine "prac_trials_Simon"
  prac_trials_SimonClock = new util.Clock();
  prac_stim1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_stim1_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.7), 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  prac_stim2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_stim2_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.7, 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  prac_resp1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp1_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  prac_resp2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp2_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  prac_resp_Simon = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  prac_score_heading_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_heading_Simon',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  prac_score_value_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_value_Simon',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -7.0 
  });
  
  prac_time_remaining1_Simon = new visual.Progress({
      win: psychoJS.window, name: 'prac_time_remaining1_Simon',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -8
  })
  // Initialize components for Routine "tooSlow_Simon"
  tooSlow_SimonClock = new util.Clock();
  go_faster_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'go_faster_Simon',
    text: 'GO FASTER',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.05], draggable: false, height: 0.07,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  timeOut_score_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'timeOut_score_Simon',
    text: 'Score -1',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.05)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  prac_time_remaining2_Simon = new visual.Progress({
      win: psychoJS.window, name: 'prac_time_remaining2_Simon',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -3
  })
  prac_score_heading2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_heading2_Simon',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  prac_score_value2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_value2_Simon',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  // Initialize components for Routine "prac_feedback_Simon"
  prac_feedback_SimonClock = new util.Clock();
  prac_stim1_feedback_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_stim1_feedback_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.7), 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  prac_stim2_feedback_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_stim2_feedback_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.7, 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  prac_resp1_feedback_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp1_feedback_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  prac_resp2_feedback_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_resp2_feedback_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  prac_feedback_text_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_feedback_text_Simon',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  prac_feedback_text2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_feedback_text2_Simon',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.1)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -7.0 
  });
  
  prac_feedback1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_feedback1_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), 0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  prac_feedback2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_feedback2_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, 0.0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -9.0 
  });
  prac_score_heading3_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_heading3_Simon',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -10.0 
  });
  
  prac_score_value3_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_score_value3_Simon',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -11.0 
  });
  
  prac_time_remaining3_Simon = new visual.Progress({
      win: psychoJS.window, name: 'prac_time_remaining3_Simon',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -12
  })
  // Initialize components for Routine "pass_or_fail_Simon"
  pass_or_fail_SimonClock = new util.Clock();
  // Initialize components for Routine "prac_failed_Simon"
  prac_failed_SimonClock = new util.Clock();
  prac_failed_instructions1_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions1_Simon',
    text: 'You did not reach the minimum score of 5 to unlock the critical trials. \nPlease review the instructions again.\nAn arrow will appear on the left or right side of the screen. From the two options below, select the one that says which direction the arrow is pointing. Try to respond quickly. You will see GO FASTER if you do not respond fast enough.\nPress the Spacebar to repeat the practice trials.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.29], draggable: false, height: 0.035,  wrapWidth: 1.35, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  prac_failed_instructions2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions2_Simon',
    text: 'To select the left option,\npress Q',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  prac_failed_instructions3_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions3_Simon',
    text: 'To select the right option,\npress P',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  prac_failed_instructions4_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'prac_failed_instructions4_Simon',
    text: 'Arrow pointing\nleft',
    font: 'Arial',
    units: undefined, 
    pos: [0.7, 0.14], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -4.0 
  });
  
  prac_failed_stim1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_stim1_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.7), 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -5.0 
  });
  prac_failed_stim2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_stim2_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.7, 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -6.0 
  });
  prac_failed_resp1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_resp1_Simon', units : undefined, 
    image : 'stim/Right.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  prac_failed_resp2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_resp2_Simon', units : undefined, 
    image : 'stim/Left.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  prac_failed_feedback1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_feedback1_Simon', units : undefined, 
    image : 'stim/Incorrect.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.07)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -9.0 
  });
  prac_failed_feedback2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'prac_failed_feedback2_Simon', units : undefined, 
    image : 'stim/Correct.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.07)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -10.0 
  });
  prac_failed_key_Simon = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "prac_passed_Simon"
  prac_passed_SimonClock = new util.Clock();
  crit_instructions1_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions1_Simon',
    text: 'Now you are ready to begin the critical trials.\nPlease review the instructions one more time.\nYou will have 120 seconds to earn as many points as possible. An arrow will appear on the left or right side of the screen. From the two options below, select the one that says which direction the arrow is pointing.\nPress the Spacebar to begin the critical trials.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.29], draggable: false, height: 0.035,  wrapWidth: 1.35, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  crit_instructions2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions2_Simon',
    text: 'To select this option,\npress Q',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.45), (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  crit_instructions3_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions3_Simon',
    text: 'To select this option,\npress P',
    font: 'Arial',
    units: undefined, 
    pos: [0.45, (- 0.4)], draggable: false, height: 0.04,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  crit_instructions4_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_instructions4_Simon',
    text: 'Arrow pointing\nright',
    font: 'Arial',
    units: undefined, 
    pos: [(- 0.7), 0.14], draggable: false, height: 0.03,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  crit_example_stim1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_stim1_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.7), 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  crit_example_stim2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_stim2_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.7, 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -5.0 
  });
  crit_example_resp1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_resp1_Simon', units : undefined, 
    image : 'stim/Left.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -6.0 
  });
  crit_example_resp2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_resp2_Simon', units : undefined, 
    image : 'stim/Right.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.25)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -7.0 
  });
  crit_example_feedback1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_feedback1_Simon', units : undefined, 
    image : 'stim/Incorrect.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.07)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  crit_example_feedback2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_example_feedback2_Simon', units : undefined, 
    image : 'stim/Correct.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.07)], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -9.0 
  });
  begin_crit_Simon = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  // Initialize components for Routine "crit_countdown_Simon"
  crit_countdown_SimonClock = new util.Clock();
  critCount3_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount3_Simon',
    text: '3',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  critCount2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount2_Simon',
    text: '2',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  critCount1_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount1_Simon',
    text: '1',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  critCount_heading_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'critCount_heading_Simon',
    text: 'Critical Trials',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.35], draggable: false, height: 0.06,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  // Initialize components for Routine "crit_trials_Simon"
  crit_trials_SimonClock = new util.Clock();
  crit_stim1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_stim1_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.7), 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  crit_stim2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_stim2_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.7, 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  crit_resp1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp1_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  crit_resp2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp2_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  crit_resp_Simon = new core.Keyboard({psychoJS: psychoJS, clock: new util.Clock(), waitForStart: true});
  
  crit_score_heading_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_heading_Simon',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  crit_score_value_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_value_Simon',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -7.0 
  });
  
  crit_time_remaining1_Simon = new visual.Progress({
      win: psychoJS.window, name: 'crit_time_remaining1_Simon',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -8
  })
  // Initialize components for Routine "crit_feedback_Simon"
  crit_feedback_SimonClock = new util.Clock();
  crit_stim1_feedback_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_stim1_feedback_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.7), 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -1.0 
  });
  crit_stim2_feedback_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_stim2_feedback_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.7, 0.03], 
    draggable: false,
    size : [0.13, 0.13],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -2.0 
  });
  crit_resp1_feedback_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp1_feedback_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -3.0 
  });
  crit_resp2_feedback_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_resp2_feedback_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, (- 0.2)], 
    draggable: false,
    size : [0.3, 0.2],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -4.0 
  });
  crit_feedback_text_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_feedback_text_Simon',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -6.0 
  });
  
  crit_feedback_text2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_feedback_text2_Simon',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.1)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -7.0 
  });
  
  crit_feedback1_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_feedback1_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [(- 0.45), 0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -8.0 
  });
  crit_feedback2_Simon = new visual.ImageStim({
    win : psychoJS.window,
    name : 'crit_feedback2_Simon', units : undefined, 
    image : 'default.png', mask : undefined,
    anchor : 'center',
    ori : 0.0, 
    pos : [0.45, 0.0], 
    draggable: false,
    size : [0.1, 0.1],
    color : new util.Color([1,1,1]), opacity : undefined,
    flipHoriz : false, flipVert : false,
    texRes : 128.0, interpolate : true, depth : -9.0 
  });
  crit_score_heading2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_heading2_Simon',
    text: 'Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.42], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -10.0 
  });
  
  crit_score_value2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'crit_score_value2_Simon',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0.62, 0.35], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -11.0 
  });
  
  crit_time_remaining2_Simon = new visual.Progress({
      win: psychoJS.window, name: 'crit_time_remaining2_Simon',
      progress: 0.0,
      pos: [(- 0.73), 0.42], size: [1.2, 0.05], anchor: 'top-left', units: 'height',
      barColor: 'white', backColor: null, borderColor: 'white', colorSpace: 'rgb',
      lineWidth: 4.0, opacity: 1.0, ori: 0.0,
      depth: -12
  })
  // Initialize components for Routine "finished_Simon"
  finished_SimonClock = new util.Clock();
  finished_text_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'finished_text_Simon',
    text: 'You have finished the last game!',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.25], draggable: false, height: 0.06,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: 0.0 
  });
  
  finished_text2_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'finished_text2_Simon',
    text: 'The task will close automatically.',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.15], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -1.0 
  });
  
  final_score_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'final_score_Simon',
    text: 'Final Score:',
    font: 'Arial',
    units: undefined, 
    pos: [0, 0.05], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -2.0 
  });
  
  final_score_vlaue_Simon = new visual.TextStim({
    win: psychoJS.window,
    name: 'final_score_vlaue_Simon',
    text: '',
    font: 'Arial',
    units: undefined, 
    pos: [0, (- 0.02)], draggable: false, height: 0.05,  wrapWidth: undefined, ori: 0.0,
    languageStyle: 'LTR',
    color: new util.Color('white'),  opacity: undefined,
    depth: -3.0 
  });
  
  // Create some handy timers
  globalClock = new util.Clock();  // to track the time since experiment started
  routineTimer = new util.CountdownTimer();  // to track time remaining of each (non-slip) routine
  
  return Scheduler.Event.NEXT;
}


var t;
var frameN;
var continueRoutine;
var routineForceEnded;
var welcomeMaxDurationReached;
var _begin_Stroop_allKeys;
var welcomeMaxDuration;
var welcomeComponents;
function welcomeRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'welcome' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    welcomeClock.reset();
    routineTimer.reset();
    welcomeMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from save_platform
    psychoJS.experiment.addData("Platform", "Online");
    
    begin_Stroop.keys = undefined;
    begin_Stroop.rt = undefined;
    _begin_Stroop_allKeys = [];
    welcomeMaxDuration = null
    // keep track of which components have finished
    welcomeComponents = [];
    welcomeComponents.push(welcome_txt);
    welcomeComponents.push(welcome_txt2);
    welcomeComponents.push(begin_Stroop);
    
    welcomeComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function welcomeRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'welcome' ---
    // get current time
    t = welcomeClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *welcome_txt* updates
    if (t >= 0.0 && welcome_txt.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      welcome_txt.tStart = t;  // (not accounting for frame time here)
      welcome_txt.frameNStart = frameN;  // exact frame index
      
      welcome_txt.setAutoDraw(true);
    }
    
    
    // if welcome_txt is active this frame...
    if (welcome_txt.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *welcome_txt2* updates
    if (t >= 0.0 && welcome_txt2.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      welcome_txt2.tStart = t;  // (not accounting for frame time here)
      welcome_txt2.frameNStart = frameN;  // exact frame index
      
      welcome_txt2.setAutoDraw(true);
    }
    
    
    // if welcome_txt2 is active this frame...
    if (welcome_txt2.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *begin_Stroop* updates
    if (t >= 1.5 && begin_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      begin_Stroop.tStart = t;  // (not accounting for frame time here)
      begin_Stroop.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      begin_Stroop.clock.reset();
      begin_Stroop.start();
    }
    
    // if begin_Stroop is active this frame...
    if (begin_Stroop.status === PsychoJS.Status.STARTED) {
      let theseKeys = begin_Stroop.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _begin_Stroop_allKeys = _begin_Stroop_allKeys.concat(theseKeys);
      if (_begin_Stroop_allKeys.length > 0) {
        begin_Stroop.keys = _begin_Stroop_allKeys[_begin_Stroop_allKeys.length - 1].name;  // just the last key pressed
        begin_Stroop.rt = _begin_Stroop_allKeys[_begin_Stroop_allKeys.length - 1].rt;
        begin_Stroop.duration = _begin_Stroop_allKeys[_begin_Stroop_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    welcomeComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function welcomeRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'welcome' ---
    welcomeComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    begin_Stroop.stop();
    // the Routine "welcome" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_instructions_StroopMaxDurationReached;
var _begin_prac_Stroop_allKeys;
var prac_instructions_StroopMaxDuration;
var prac_instructions_StroopComponents;
function prac_instructions_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_instructions_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_instructions_StroopClock.reset();
    routineTimer.reset();
    prac_instructions_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode1_Stroop
    // Translating...
    begin_prac_Stroop.keys = undefined;
    begin_prac_Stroop.rt = undefined;
    _begin_prac_Stroop_allKeys = [];
    prac_instructions_StroopMaxDuration = null
    // keep track of which components have finished
    prac_instructions_StroopComponents = [];
    prac_instructions_StroopComponents.push(prac_instructions1_Stroop);
    prac_instructions_StroopComponents.push(prac_instructions2_Stroop);
    prac_instructions_StroopComponents.push(prac_instructions3_Stroop);
    prac_instructions_StroopComponents.push(prac_instructions4_Stroop);
    prac_instructions_StroopComponents.push(prac_instructions5_Stroop);
    prac_instructions_StroopComponents.push(prac_instructions6_Stroop);
    prac_instructions_StroopComponents.push(prac_example_stim1_Stroop);
    prac_instructions_StroopComponents.push(prac_example_resp1_Stroop);
    prac_instructions_StroopComponents.push(prac_example_resp2_Stroop);
    prac_instructions_StroopComponents.push(prac_example_feedback1_Stroop);
    prac_instructions_StroopComponents.push(prac_example_feedback2_Stroop);
    prac_instructions_StroopComponents.push(begin_prac_Stroop);
    
    prac_instructions_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_instructions_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_instructions_Stroop' ---
    // get current time
    t = prac_instructions_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Translating...
    
    // *prac_instructions1_Stroop* updates
    if (t >= 0.0 && prac_instructions1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions1_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_instructions1_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_instructions1_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_instructions1_Stroop is active this frame...
    if (prac_instructions1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions2_Stroop* updates
    if (t >= 0.0 && prac_instructions2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_instructions2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_instructions2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_instructions2_Stroop is active this frame...
    if (prac_instructions2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions3_Stroop* updates
    if (t >= 0.0 && prac_instructions3_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions3_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_instructions3_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_instructions3_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_instructions3_Stroop is active this frame...
    if (prac_instructions3_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions4_Stroop* updates
    if (t >= 0.0 && prac_instructions4_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions4_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_instructions4_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_instructions4_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_instructions4_Stroop is active this frame...
    if (prac_instructions4_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions5_Stroop* updates
    if (t >= 0.0 && prac_instructions5_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions5_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_instructions5_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_instructions5_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_instructions5_Stroop is active this frame...
    if (prac_instructions5_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions6_Stroop* updates
    if (t >= 0.0 && prac_instructions6_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions6_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_instructions6_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_instructions6_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_instructions6_Stroop is active this frame...
    if (prac_instructions6_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_stim1_Stroop* updates
    if (t >= 0 && prac_example_stim1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_stim1_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_example_stim1_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_example_stim1_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_example_stim1_Stroop is active this frame...
    if (prac_example_stim1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_resp1_Stroop* updates
    if (t >= 0.0 && prac_example_resp1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_resp1_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_example_resp1_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_example_resp1_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_example_resp1_Stroop is active this frame...
    if (prac_example_resp1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_resp2_Stroop* updates
    if (t >= 0.0 && prac_example_resp2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_resp2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_example_resp2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_example_resp2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_example_resp2_Stroop is active this frame...
    if (prac_example_resp2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_feedback1_Stroop* updates
    if (t >= 0.0 && prac_example_feedback1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_feedback1_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_example_feedback1_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_example_feedback1_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_example_feedback1_Stroop is active this frame...
    if (prac_example_feedback1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_feedback2_Stroop* updates
    if (t >= 0.0 && prac_example_feedback2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_feedback2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_example_feedback2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_example_feedback2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_example_feedback2_Stroop is active this frame...
    if (prac_example_feedback2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *begin_prac_Stroop* updates
    if (t >= 3 && begin_prac_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      begin_prac_Stroop.tStart = t;  // (not accounting for frame time here)
      begin_prac_Stroop.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      begin_prac_Stroop.clock.reset();
      begin_prac_Stroop.start();
    }
    
    // if begin_prac_Stroop is active this frame...
    if (begin_prac_Stroop.status === PsychoJS.Status.STARTED) {
      let theseKeys = begin_prac_Stroop.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _begin_prac_Stroop_allKeys = _begin_prac_Stroop_allKeys.concat(theseKeys);
      if (_begin_prac_Stroop_allKeys.length > 0) {
        begin_prac_Stroop.keys = _begin_prac_Stroop_allKeys[_begin_prac_Stroop_allKeys.length - 1].name;  // just the last key pressed
        begin_prac_Stroop.rt = _begin_prac_Stroop_allKeys[_begin_prac_Stroop_allKeys.length - 1].rt;
        begin_prac_Stroop.duration = _begin_prac_Stroop_allKeys[_begin_prac_Stroop_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_instructions_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_instructions_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_instructions_Stroop' ---
    prac_instructions_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Translating...
    begin_prac_Stroop.stop();
    // Run 'End Routine' code from runningClock_Stroop
    runningClock.reset();
    
    // the Routine "prac_instructions_Stroop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_repeat_Stroop;
function prac_repeat_StroopLoopBegin(prac_repeat_StroopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    prac_repeat_Stroop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 999, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: undefined, name: 'prac_repeat_Stroop'
    });
    psychoJS.experiment.addLoop(prac_repeat_Stroop); // add the loop to the experiment
    currentLoop = prac_repeat_Stroop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    prac_repeat_Stroop.forEach(function() {
      snapshot = prac_repeat_Stroop.getSnapshot();
    
      prac_repeat_StroopLoopScheduler.add(importConditions(snapshot));
      prac_repeat_StroopLoopScheduler.add(prac_countdown_StroopRoutineBegin(snapshot));
      prac_repeat_StroopLoopScheduler.add(prac_countdown_StroopRoutineEachFrame());
      prac_repeat_StroopLoopScheduler.add(prac_countdown_StroopRoutineEnd(snapshot));
      const practice_loop_StroopLoopScheduler = new Scheduler(psychoJS);
      prac_repeat_StroopLoopScheduler.add(practice_loop_StroopLoopBegin(practice_loop_StroopLoopScheduler, snapshot));
      prac_repeat_StroopLoopScheduler.add(practice_loop_StroopLoopScheduler);
      prac_repeat_StroopLoopScheduler.add(practice_loop_StroopLoopEnd);
      prac_repeat_StroopLoopScheduler.add(pass_or_fail_StroopRoutineBegin(snapshot));
      prac_repeat_StroopLoopScheduler.add(pass_or_fail_StroopRoutineEachFrame());
      prac_repeat_StroopLoopScheduler.add(pass_or_fail_StroopRoutineEnd(snapshot));
      prac_repeat_StroopLoopScheduler.add(prac_failed_StroopRoutineBegin(snapshot));
      prac_repeat_StroopLoopScheduler.add(prac_failed_StroopRoutineEachFrame());
      prac_repeat_StroopLoopScheduler.add(prac_failed_StroopRoutineEnd(snapshot));
      prac_repeat_StroopLoopScheduler.add(prac_repeat_StroopLoopEndIteration(prac_repeat_StroopLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


var practice_loop_Stroop;
function practice_loop_StroopLoopBegin(practice_loop_StroopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    practice_loop_Stroop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 999, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'stim/stim_sheet_Stroop.xlsx',
      seed: undefined, name: 'practice_loop_Stroop'
    });
    psychoJS.experiment.addLoop(practice_loop_Stroop); // add the loop to the experiment
    currentLoop = practice_loop_Stroop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    practice_loop_Stroop.forEach(function() {
      snapshot = practice_loop_Stroop.getSnapshot();
    
      practice_loop_StroopLoopScheduler.add(importConditions(snapshot));
      practice_loop_StroopLoopScheduler.add(prac_trials_StroopRoutineBegin(snapshot));
      practice_loop_StroopLoopScheduler.add(prac_trials_StroopRoutineEachFrame());
      practice_loop_StroopLoopScheduler.add(prac_trials_StroopRoutineEnd(snapshot));
      practice_loop_StroopLoopScheduler.add(tooSlow_StroopRoutineBegin(snapshot));
      practice_loop_StroopLoopScheduler.add(tooSlow_StroopRoutineEachFrame());
      practice_loop_StroopLoopScheduler.add(tooSlow_StroopRoutineEnd(snapshot));
      practice_loop_StroopLoopScheduler.add(prac_feedback_StroopRoutineBegin(snapshot));
      practice_loop_StroopLoopScheduler.add(prac_feedback_StroopRoutineEachFrame());
      practice_loop_StroopLoopScheduler.add(prac_feedback_StroopRoutineEnd(snapshot));
      practice_loop_StroopLoopScheduler.add(practice_loop_StroopLoopEndIteration(practice_loop_StroopLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function practice_loop_StroopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(practice_loop_Stroop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function practice_loop_StroopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


async function prac_repeat_StroopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(prac_repeat_Stroop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function prac_repeat_StroopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var critical_loop_Stroop;
function critical_loop_StroopLoopBegin(critical_loop_StroopLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    critical_loop_Stroop = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 999, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'stim/stim_sheet_Stroop.xlsx',
      seed: undefined, name: 'critical_loop_Stroop'
    });
    psychoJS.experiment.addLoop(critical_loop_Stroop); // add the loop to the experiment
    currentLoop = critical_loop_Stroop;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    critical_loop_Stroop.forEach(function() {
      snapshot = critical_loop_Stroop.getSnapshot();
    
      critical_loop_StroopLoopScheduler.add(importConditions(snapshot));
      critical_loop_StroopLoopScheduler.add(crit_trials_StroopRoutineBegin(snapshot));
      critical_loop_StroopLoopScheduler.add(crit_trials_StroopRoutineEachFrame());
      critical_loop_StroopLoopScheduler.add(crit_trials_StroopRoutineEnd(snapshot));
      critical_loop_StroopLoopScheduler.add(crit_feedback_StroopRoutineBegin(snapshot));
      critical_loop_StroopLoopScheduler.add(crit_feedback_StroopRoutineEachFrame());
      critical_loop_StroopLoopScheduler.add(crit_feedback_StroopRoutineEnd(snapshot));
      critical_loop_StroopLoopScheduler.add(critical_loop_StroopLoopEndIteration(critical_loop_StroopLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function critical_loop_StroopLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(critical_loop_Stroop);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function critical_loop_StroopLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var prac_repeat_Flanker;
function prac_repeat_FlankerLoopBegin(prac_repeat_FlankerLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    prac_repeat_Flanker = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 999, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: undefined, name: 'prac_repeat_Flanker'
    });
    psychoJS.experiment.addLoop(prac_repeat_Flanker); // add the loop to the experiment
    currentLoop = prac_repeat_Flanker;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    prac_repeat_Flanker.forEach(function() {
      snapshot = prac_repeat_Flanker.getSnapshot();
    
      prac_repeat_FlankerLoopScheduler.add(importConditions(snapshot));
      prac_repeat_FlankerLoopScheduler.add(prac_countdown_FlankerRoutineBegin(snapshot));
      prac_repeat_FlankerLoopScheduler.add(prac_countdown_FlankerRoutineEachFrame());
      prac_repeat_FlankerLoopScheduler.add(prac_countdown_FlankerRoutineEnd(snapshot));
      const practice_loop_FlankerLoopScheduler = new Scheduler(psychoJS);
      prac_repeat_FlankerLoopScheduler.add(practice_loop_FlankerLoopBegin(practice_loop_FlankerLoopScheduler, snapshot));
      prac_repeat_FlankerLoopScheduler.add(practice_loop_FlankerLoopScheduler);
      prac_repeat_FlankerLoopScheduler.add(practice_loop_FlankerLoopEnd);
      prac_repeat_FlankerLoopScheduler.add(pass_or_fail_FlankerRoutineBegin(snapshot));
      prac_repeat_FlankerLoopScheduler.add(pass_or_fail_FlankerRoutineEachFrame());
      prac_repeat_FlankerLoopScheduler.add(pass_or_fail_FlankerRoutineEnd(snapshot));
      prac_repeat_FlankerLoopScheduler.add(prac_failed_FlankerRoutineBegin(snapshot));
      prac_repeat_FlankerLoopScheduler.add(prac_failed_FlankerRoutineEachFrame());
      prac_repeat_FlankerLoopScheduler.add(prac_failed_FlankerRoutineEnd(snapshot));
      prac_repeat_FlankerLoopScheduler.add(prac_repeat_FlankerLoopEndIteration(prac_repeat_FlankerLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


var practice_loop_Flanker;
function practice_loop_FlankerLoopBegin(practice_loop_FlankerLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    practice_loop_Flanker = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 999, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'stim/stim_sheet_Flanker.xlsx',
      seed: undefined, name: 'practice_loop_Flanker'
    });
    psychoJS.experiment.addLoop(practice_loop_Flanker); // add the loop to the experiment
    currentLoop = practice_loop_Flanker;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    practice_loop_Flanker.forEach(function() {
      snapshot = practice_loop_Flanker.getSnapshot();
    
      practice_loop_FlankerLoopScheduler.add(importConditions(snapshot));
      practice_loop_FlankerLoopScheduler.add(prac_trials_FlankerRoutineBegin(snapshot));
      practice_loop_FlankerLoopScheduler.add(prac_trials_FlankerRoutineEachFrame());
      practice_loop_FlankerLoopScheduler.add(prac_trials_FlankerRoutineEnd(snapshot));
      practice_loop_FlankerLoopScheduler.add(tooSlow_FlankerRoutineBegin(snapshot));
      practice_loop_FlankerLoopScheduler.add(tooSlow_FlankerRoutineEachFrame());
      practice_loop_FlankerLoopScheduler.add(tooSlow_FlankerRoutineEnd(snapshot));
      practice_loop_FlankerLoopScheduler.add(prac_feedback_FlankerRoutineBegin(snapshot));
      practice_loop_FlankerLoopScheduler.add(prac_feedback_FlankerRoutineEachFrame());
      practice_loop_FlankerLoopScheduler.add(prac_feedback_FlankerRoutineEnd(snapshot));
      practice_loop_FlankerLoopScheduler.add(practice_loop_FlankerLoopEndIteration(practice_loop_FlankerLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function practice_loop_FlankerLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(practice_loop_Flanker);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function practice_loop_FlankerLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


async function prac_repeat_FlankerLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(prac_repeat_Flanker);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function prac_repeat_FlankerLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var critical_loop_Flanker;
function critical_loop_FlankerLoopBegin(critical_loop_FlankerLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    critical_loop_Flanker = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 999, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'stim/stim_sheet_Flanker.xlsx',
      seed: undefined, name: 'critical_loop_Flanker'
    });
    psychoJS.experiment.addLoop(critical_loop_Flanker); // add the loop to the experiment
    currentLoop = critical_loop_Flanker;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    critical_loop_Flanker.forEach(function() {
      snapshot = critical_loop_Flanker.getSnapshot();
    
      critical_loop_FlankerLoopScheduler.add(importConditions(snapshot));
      critical_loop_FlankerLoopScheduler.add(crit_trials_FlankerRoutineBegin(snapshot));
      critical_loop_FlankerLoopScheduler.add(crit_trials_FlankerRoutineEachFrame());
      critical_loop_FlankerLoopScheduler.add(crit_trials_FlankerRoutineEnd(snapshot));
      critical_loop_FlankerLoopScheduler.add(crit_feedback_FlankerRoutineBegin(snapshot));
      critical_loop_FlankerLoopScheduler.add(crit_feedback_FlankerRoutineEachFrame());
      critical_loop_FlankerLoopScheduler.add(crit_feedback_FlankerRoutineEnd(snapshot));
      critical_loop_FlankerLoopScheduler.add(critical_loop_FlankerLoopEndIteration(critical_loop_FlankerLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function critical_loop_FlankerLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(critical_loop_Flanker);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function critical_loop_FlankerLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var prac_repeat_Simon;
function prac_repeat_SimonLoopBegin(prac_repeat_SimonLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    prac_repeat_Simon = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 999, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: undefined,
      seed: undefined, name: 'prac_repeat_Simon'
    });
    psychoJS.experiment.addLoop(prac_repeat_Simon); // add the loop to the experiment
    currentLoop = prac_repeat_Simon;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    prac_repeat_Simon.forEach(function() {
      snapshot = prac_repeat_Simon.getSnapshot();
    
      prac_repeat_SimonLoopScheduler.add(importConditions(snapshot));
      prac_repeat_SimonLoopScheduler.add(prac_countdown_SimonRoutineBegin(snapshot));
      prac_repeat_SimonLoopScheduler.add(prac_countdown_SimonRoutineEachFrame());
      prac_repeat_SimonLoopScheduler.add(prac_countdown_SimonRoutineEnd(snapshot));
      const practice_loop_SimonLoopScheduler = new Scheduler(psychoJS);
      prac_repeat_SimonLoopScheduler.add(practice_loop_SimonLoopBegin(practice_loop_SimonLoopScheduler, snapshot));
      prac_repeat_SimonLoopScheduler.add(practice_loop_SimonLoopScheduler);
      prac_repeat_SimonLoopScheduler.add(practice_loop_SimonLoopEnd);
      prac_repeat_SimonLoopScheduler.add(pass_or_fail_SimonRoutineBegin(snapshot));
      prac_repeat_SimonLoopScheduler.add(pass_or_fail_SimonRoutineEachFrame());
      prac_repeat_SimonLoopScheduler.add(pass_or_fail_SimonRoutineEnd(snapshot));
      prac_repeat_SimonLoopScheduler.add(prac_failed_SimonRoutineBegin(snapshot));
      prac_repeat_SimonLoopScheduler.add(prac_failed_SimonRoutineEachFrame());
      prac_repeat_SimonLoopScheduler.add(prac_failed_SimonRoutineEnd(snapshot));
      prac_repeat_SimonLoopScheduler.add(prac_repeat_SimonLoopEndIteration(prac_repeat_SimonLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


var practice_loop_Simon;
function practice_loop_SimonLoopBegin(practice_loop_SimonLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    practice_loop_Simon = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 999, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'stim/stim_sheet_Simon.xlsx',
      seed: undefined, name: 'practice_loop_Simon'
    });
    psychoJS.experiment.addLoop(practice_loop_Simon); // add the loop to the experiment
    currentLoop = practice_loop_Simon;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    practice_loop_Simon.forEach(function() {
      snapshot = practice_loop_Simon.getSnapshot();
    
      practice_loop_SimonLoopScheduler.add(importConditions(snapshot));
      practice_loop_SimonLoopScheduler.add(prac_trials_SimonRoutineBegin(snapshot));
      practice_loop_SimonLoopScheduler.add(prac_trials_SimonRoutineEachFrame());
      practice_loop_SimonLoopScheduler.add(prac_trials_SimonRoutineEnd(snapshot));
      practice_loop_SimonLoopScheduler.add(tooSlow_SimonRoutineBegin(snapshot));
      practice_loop_SimonLoopScheduler.add(tooSlow_SimonRoutineEachFrame());
      practice_loop_SimonLoopScheduler.add(tooSlow_SimonRoutineEnd(snapshot));
      practice_loop_SimonLoopScheduler.add(prac_feedback_SimonRoutineBegin(snapshot));
      practice_loop_SimonLoopScheduler.add(prac_feedback_SimonRoutineEachFrame());
      practice_loop_SimonLoopScheduler.add(prac_feedback_SimonRoutineEnd(snapshot));
      practice_loop_SimonLoopScheduler.add(practice_loop_SimonLoopEndIteration(practice_loop_SimonLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function practice_loop_SimonLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(practice_loop_Simon);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function practice_loop_SimonLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


async function prac_repeat_SimonLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(prac_repeat_Simon);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function prac_repeat_SimonLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var critical_loop_Simon;
function critical_loop_SimonLoopBegin(critical_loop_SimonLoopScheduler, snapshot) {
  return async function() {
    TrialHandler.fromSnapshot(snapshot); // update internal variables (.thisN etc) of the loop
    
    // set up handler to look after randomisation of conditions etc
    critical_loop_Simon = new TrialHandler({
      psychoJS: psychoJS,
      nReps: 999, method: TrialHandler.Method.RANDOM,
      extraInfo: expInfo, originPath: undefined,
      trialList: 'stim/stim_sheet_Simon.xlsx',
      seed: undefined, name: 'critical_loop_Simon'
    });
    psychoJS.experiment.addLoop(critical_loop_Simon); // add the loop to the experiment
    currentLoop = critical_loop_Simon;  // we're now the current loop
    
    // Schedule all the trials in the trialList:
    critical_loop_Simon.forEach(function() {
      snapshot = critical_loop_Simon.getSnapshot();
    
      critical_loop_SimonLoopScheduler.add(importConditions(snapshot));
      critical_loop_SimonLoopScheduler.add(crit_trials_SimonRoutineBegin(snapshot));
      critical_loop_SimonLoopScheduler.add(crit_trials_SimonRoutineEachFrame());
      critical_loop_SimonLoopScheduler.add(crit_trials_SimonRoutineEnd(snapshot));
      critical_loop_SimonLoopScheduler.add(crit_feedback_SimonRoutineBegin(snapshot));
      critical_loop_SimonLoopScheduler.add(crit_feedback_SimonRoutineEachFrame());
      critical_loop_SimonLoopScheduler.add(crit_feedback_SimonRoutineEnd(snapshot));
      critical_loop_SimonLoopScheduler.add(critical_loop_SimonLoopEndIteration(critical_loop_SimonLoopScheduler, snapshot));
    });
    
    return Scheduler.Event.NEXT;
  }
}


async function critical_loop_SimonLoopEnd() {
  // terminate loop
  psychoJS.experiment.removeLoop(critical_loop_Simon);
  // update the current loop from the ExperimentHandler
  if (psychoJS.experiment._unfinishedLoops.length>0)
    currentLoop = psychoJS.experiment._unfinishedLoops.at(-1);
  else
    currentLoop = psychoJS.experiment;  // so we use addData from the experiment
  return Scheduler.Event.NEXT;
}


function critical_loop_SimonLoopEndIteration(scheduler, snapshot) {
  // ------Prepare for next entry------
  return async function () {
    if (typeof snapshot !== 'undefined') {
      // ------Check if user ended loop early------
      if (snapshot.finished) {
        // Check for and save orphaned data
        if (psychoJS.experiment.isEntryEmpty()) {
          psychoJS.experiment.nextEntry(snapshot);
        }
        scheduler.stop();
      } else {
        psychoJS.experiment.nextEntry(snapshot);
      }
    return Scheduler.Event.NEXT;
    }
  };
}


var prac_countdown_StroopMaxDurationReached;
var prac_countdown_StroopMaxDuration;
var prac_countdown_StroopComponents;
function prac_countdown_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_countdown_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_countdown_StroopClock.reset(routineTimer.getTime());
    routineTimer.add(3.000000);
    prac_countdown_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode2_Stroop
    if ((skipStroop === true)) {
        prac_repeat_Stroop.finished = true;
        continueRoutine = false;
    }
    
    // Run 'Begin Routine' code from TrackPracReps_Stroop
    PracRepeats += 1;
    
    prac_countdown_StroopMaxDuration = null
    // keep track of which components have finished
    prac_countdown_StroopComponents = [];
    prac_countdown_StroopComponents.push(pracCount3_Stroop);
    prac_countdown_StroopComponents.push(pracCount2_Stroop);
    prac_countdown_StroopComponents.push(pracCount1_Stroop);
    prac_countdown_StroopComponents.push(pracCount_heading_Stroop);
    
    prac_countdown_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


var frameRemains;
function prac_countdown_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_countdown_Stroop' ---
    // get current time
    t = prac_countdown_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *pracCount3_Stroop* updates
    if (t >= 0.0 && pracCount3_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount3_Stroop.tStart = t;  // (not accounting for frame time here)
      pracCount3_Stroop.frameNStart = frameN;  // exact frame index
      
      pracCount3_Stroop.setAutoDraw(true);
    }
    
    
    // if pracCount3_Stroop is active this frame...
    if (pracCount3_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount3_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount3_Stroop.tStop = t;  // not accounting for scr refresh
      pracCount3_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      pracCount3_Stroop.status = PsychoJS.Status.FINISHED;
      pracCount3_Stroop.setAutoDraw(false);
    }
    
    
    // *pracCount2_Stroop* updates
    if (t >= 1.0 && pracCount2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount2_Stroop.tStart = t;  // (not accounting for frame time here)
      pracCount2_Stroop.frameNStart = frameN;  // exact frame index
      
      pracCount2_Stroop.setAutoDraw(true);
    }
    
    
    // if pracCount2_Stroop is active this frame...
    if (pracCount2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 1.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount2_Stroop.tStop = t;  // not accounting for scr refresh
      pracCount2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      pracCount2_Stroop.status = PsychoJS.Status.FINISHED;
      pracCount2_Stroop.setAutoDraw(false);
    }
    
    
    // *pracCount1_Stroop* updates
    if (t >= 2 && pracCount1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount1_Stroop.tStart = t;  // (not accounting for frame time here)
      pracCount1_Stroop.frameNStart = frameN;  // exact frame index
      
      pracCount1_Stroop.setAutoDraw(true);
    }
    
    
    // if pracCount1_Stroop is active this frame...
    if (pracCount1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 2 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount1_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount1_Stroop.tStop = t;  // not accounting for scr refresh
      pracCount1_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      pracCount1_Stroop.status = PsychoJS.Status.FINISHED;
      pracCount1_Stroop.setAutoDraw(false);
    }
    
    
    // *pracCount_heading_Stroop* updates
    if (t >= 0.0 && pracCount_heading_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount_heading_Stroop.tStart = t;  // (not accounting for frame time here)
      pracCount_heading_Stroop.frameNStart = frameN;  // exact frame index
      
      pracCount_heading_Stroop.setAutoDraw(true);
    }
    
    
    // if pracCount_heading_Stroop is active this frame...
    if (pracCount_heading_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount_heading_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount_heading_Stroop.tStop = t;  // not accounting for scr refresh
      pracCount_heading_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      pracCount_heading_Stroop.status = PsychoJS.Status.FINISHED;
      pracCount_heading_Stroop.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_countdown_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_countdown_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_countdown_Stroop' ---
    prac_countdown_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from trialClock_Stroop
    trialClock.reset();
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (prac_countdown_StroopMaxDurationReached) {
        prac_countdown_StroopClock.add(prac_countdown_StroopMaxDuration);
    } else {
        prac_countdown_StroopClock.add(3.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_trials_StroopMaxDurationReached;
var _prac_resp_Stroop_allKeys;
var prac_trials_StroopMaxDuration;
var prac_trials_StroopComponents;
function prac_trials_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_trials_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_trials_StroopClock.reset();
    routineTimer.reset();
    prac_trials_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode3_Stroop
    if ((skipStroop === true)) {
        practice_loop_Stroop.finished = true;
        continueRoutine = false;
    }
    
    prac_stim_Stroop.setImage(stim);
    prac_resp1_Stroop.setImage(resp1);
    prac_resp2_Stroop.setImage(resp2);
    prac_resp_Stroop.keys = undefined;
    prac_resp_Stroop.rt = undefined;
    _prac_resp_Stroop_allKeys = [];
    prac_score_value_Stroop.setText(score);
    // Run 'Begin Routine' code from time_out_code_Stroop
    time_out = 0;
    
    prac_trials_StroopMaxDuration = prac_timeLimit
    // keep track of which components have finished
    prac_trials_StroopComponents = [];
    prac_trials_StroopComponents.push(prac_stim_Stroop);
    prac_trials_StroopComponents.push(prac_resp1_Stroop);
    prac_trials_StroopComponents.push(prac_resp2_Stroop);
    prac_trials_StroopComponents.push(prac_resp_Stroop);
    prac_trials_StroopComponents.push(prac_score_heading_Stroop);
    prac_trials_StroopComponents.push(prac_score_value_Stroop);
    prac_trials_StroopComponents.push(prac_time_remaining1_Stroop);
    
    prac_trials_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


var timeRemaining;
function prac_trials_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_trials_Stroop' ---
    // get current time
    t = prac_trials_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // is it time to end the Routine? (based on local clock)
    if (t > prac_trials_StroopMaxDuration) {
        prac_trials_StroopMaxDurationReached = true
        continueRoutine = false
    }
    // Run 'Each Frame' code from prac_timer_Stroop
    if (trialClock.getTime() > prac_time) {
        continueRoutine = false;
        practice_loop_Stroop.finished = true;
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / prac_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *prac_stim_Stroop* updates
    if (t >= 0.0 && prac_stim_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_stim_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_stim_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_stim_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_stim_Stroop is active this frame...
    if (prac_stim_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_resp1_Stroop* updates
    if (t >= 0.0 && prac_resp1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp1_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_resp1_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_resp1_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_resp1_Stroop is active this frame...
    if (prac_resp1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_resp2_Stroop* updates
    if (t >= 0.0 && prac_resp2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_resp2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_resp2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_resp2_Stroop is active this frame...
    if (prac_resp2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_resp_Stroop* updates
    if (t >= 0.0 && prac_resp_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_resp_Stroop.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      prac_resp_Stroop.clock.reset();
      prac_resp_Stroop.start();
    }
    
    // if prac_resp_Stroop is active this frame...
    if (prac_resp_Stroop.status === PsychoJS.Status.STARTED) {
      let theseKeys = prac_resp_Stroop.getKeys({
        keyList: typeof ['q','p'] === 'string' ? [['q','p']] : ['q','p'], 
        waitRelease: false
      });
      _prac_resp_Stroop_allKeys = _prac_resp_Stroop_allKeys.concat(theseKeys);
      if (_prac_resp_Stroop_allKeys.length > 0) {
        prac_resp_Stroop.keys = _prac_resp_Stroop_allKeys[_prac_resp_Stroop_allKeys.length - 1].name;  // just the last key pressed
        prac_resp_Stroop.rt = _prac_resp_Stroop_allKeys[_prac_resp_Stroop_allKeys.length - 1].rt;
        prac_resp_Stroop.duration = _prac_resp_Stroop_allKeys[_prac_resp_Stroop_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    
    // *prac_score_heading_Stroop* updates
    if (t >= 0.0 && prac_score_heading_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_heading_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_score_heading_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_score_heading_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_score_heading_Stroop is active this frame...
    if (prac_score_heading_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_score_value_Stroop* updates
    if (t >= 0.0 && prac_score_value_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_value_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_score_value_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_score_value_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_score_value_Stroop is active this frame...
    if (prac_score_value_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_time_remaining1_Stroop* updates
    if (t >= 0 && prac_time_remaining1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      prac_time_remaining1_Stroop.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      prac_time_remaining1_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_time_remaining1_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_time_remaining1_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_time_remaining1_Stroop is active this frame...
    if (prac_time_remaining1_Stroop.status === PsychoJS.Status.STARTED) {
      // update params
      prac_time_remaining1_Stroop.setProgress(timeRemaining, false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_trials_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_trials_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_trials_Stroop' ---
    prac_trials_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    prac_resp_Stroop.stop();
    // Run 'End Routine' code from time_out_code_Stroop
    if ((! prac_resp_Stroop.keys)) {
        time_out = 1;
    } else {
        time_out = 0;
    }
    
    // the Routine "prac_trials_Stroop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var tooSlow_StroopMaxDurationReached;
var RESP;
var RT;
var maxDurationReached;
var tooSlow_StroopMaxDuration;
var tooSlow_StroopComponents;
function tooSlow_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'tooSlow_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    tooSlow_StroopClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    tooSlow_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from timeOut_score_data_Stroop
    RESP = prac_resp_Stroop.keys;
    RT = prac_resp_Stroop.rt;
    if (((trialClock.getTime() <= prac_time) && (time_out === 1))) {
        incorrect_sound.setVolume(1);
        incorrect_sound.play();
        ACC = 0;
        score -= 1;
        psychoJS.experiment.addData("RESP", RESP);
        psychoJS.experiment.addData("RT", RT);
        psychoJS.experiment.addData("Timed Out", time_out);
        psychoJS.experiment.addData("Score", score);
        psychoJS.experiment.addData("ACC", ACC);
        psychoJS.experiment.addData("PRACRIT", "Prac");
        psychoJS.experiment.addData("Task", "Stroop");
    }
    
    prac_score_value2_Stroop.setText(score);
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((time_out == 0));
    maxDurationReached = false
    tooSlow_StroopMaxDuration = null
    // keep track of which components have finished
    tooSlow_StroopComponents = [];
    tooSlow_StroopComponents.push(go_faster_Stroop);
    tooSlow_StroopComponents.push(timeOut_score_Stroop);
    tooSlow_StroopComponents.push(prac_time_remaining2_Stroop);
    tooSlow_StroopComponents.push(prac_score_heading2_Stroop);
    tooSlow_StroopComponents.push(prac_score_value2_Stroop);
    
    tooSlow_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function tooSlow_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'tooSlow_Stroop' ---
    // get current time
    t = tooSlow_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *go_faster_Stroop* updates
    if (t >= 0.0 && go_faster_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      go_faster_Stroop.tStart = t;  // (not accounting for frame time here)
      go_faster_Stroop.frameNStart = frameN;  // exact frame index
      
      go_faster_Stroop.setAutoDraw(true);
    }
    
    
    // if go_faster_Stroop is active this frame...
    if (go_faster_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (go_faster_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      go_faster_Stroop.tStop = t;  // not accounting for scr refresh
      go_faster_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      go_faster_Stroop.status = PsychoJS.Status.FINISHED;
      go_faster_Stroop.setAutoDraw(false);
    }
    
    
    // *timeOut_score_Stroop* updates
    if (t >= 0.0 && timeOut_score_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      timeOut_score_Stroop.tStart = t;  // (not accounting for frame time here)
      timeOut_score_Stroop.frameNStart = frameN;  // exact frame index
      
      timeOut_score_Stroop.setAutoDraw(true);
    }
    
    
    // if timeOut_score_Stroop is active this frame...
    if (timeOut_score_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (timeOut_score_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      timeOut_score_Stroop.tStop = t;  // not accounting for scr refresh
      timeOut_score_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      timeOut_score_Stroop.status = PsychoJS.Status.FINISHED;
      timeOut_score_Stroop.setAutoDraw(false);
    }
    
    // Run 'Each Frame' code from prac_timer2_Stroop
    if (trialClock.getTime() > prac_time) {
        continueRoutine = false;
        practice_loop_Stroop.finished = true;
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / prac_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *prac_time_remaining2_Stroop* updates
    if (t >= 0 && prac_time_remaining2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      prac_time_remaining2_Stroop.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      prac_time_remaining2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_time_remaining2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_time_remaining2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_time_remaining2_Stroop is active this frame...
    if (prac_time_remaining2_Stroop.status === PsychoJS.Status.STARTED) {
      // update params
      prac_time_remaining2_Stroop.setProgress(timeRemaining, false);
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_time_remaining2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_time_remaining2_Stroop.tStop = t;  // not accounting for scr refresh
      prac_time_remaining2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_time_remaining2_Stroop.status = PsychoJS.Status.FINISHED;
      prac_time_remaining2_Stroop.setAutoDraw(false);
    }
    
    
    // *prac_score_heading2_Stroop* updates
    if (t >= 0.0 && prac_score_heading2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_heading2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_score_heading2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_score_heading2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_score_heading2_Stroop is active this frame...
    if (prac_score_heading2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_heading2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_heading2_Stroop.tStop = t;  // not accounting for scr refresh
      prac_score_heading2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_heading2_Stroop.status = PsychoJS.Status.FINISHED;
      prac_score_heading2_Stroop.setAutoDraw(false);
    }
    
    
    // *prac_score_value2_Stroop* updates
    if (t >= 0.0 && prac_score_value2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_value2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_score_value2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_score_value2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_score_value2_Stroop is active this frame...
    if (prac_score_value2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_value2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_value2_Stroop.tStop = t;  // not accounting for scr refresh
      prac_score_value2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_value2_Stroop.status = PsychoJS.Status.FINISHED;
      prac_score_value2_Stroop.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    tooSlow_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function tooSlow_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'tooSlow_Stroop' ---
    tooSlow_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    if (routineForceEnded) {
        routineTimer.reset();} else if (tooSlow_StroopMaxDurationReached) {
        tooSlow_StroopClock.add(tooSlow_StroopMaxDuration);
    } else {
        tooSlow_StroopClock.add(1.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_feedback_StroopMaxDurationReached;
var prac_feedback_StroopMaxDuration;
var prac_feedback_StroopComponents;
function prac_feedback_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_feedback_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_feedback_StroopClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    prac_feedback_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    prac_stim_feedback_Stroop.setImage(stim);
    prac_resp1_feedback_Stroop.setImage(resp1);
    prac_resp2_feedback_Stroop.setImage(resp2);
    // Run 'Begin Routine' code from prac_feedback_data_Stroop
    RESP = prac_resp_Stroop.keys;
    RT = prac_resp_Stroop.rt;
    Trial += 1;
    if (((trialClock.getTime() <= prac_time) && (time_out === 0))) {
        psychoJS.experiment.addData("RESP", RESP);
        psychoJS.experiment.addData("RT", RT);
        psychoJS.experiment.addData("Timed Out", time_out);
        if ((RESP === CRESP)) {
            ACC = 1;
            feedback_txt = "Correct!";
            score += 1;
            score_feedback = "Score +1";
            correct_sound.setVolume(1);
            correct_sound.play();
        } else {
            ACC = 0;
            feedback_txt = "Incorrect!";
            score -= 1;
            score_feedback = "Score -1";
            incorrect_sound.setVolume(1);
            incorrect_sound.play();
        }
    }
    if ((trialClock.getTime() <= prac_time)) {
        psychoJS.experiment.addData("Trial", Trial);
    }
    
    prac_feedback_text_Stroop.setText(feedback_txt);
    prac_feedback_text2_Stroop.setText(score_feedback);
    prac_feedback1_Stroop.setImage(feedback1);
    prac_feedback2_Stroop.setImage(feedback2);
    prac_score_value3_Stroop.setText(score);
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((time_out == 1));
    maxDurationReached = false
    prac_feedback_StroopMaxDuration = null
    // keep track of which components have finished
    prac_feedback_StroopComponents = [];
    prac_feedback_StroopComponents.push(prac_stim_feedback_Stroop);
    prac_feedback_StroopComponents.push(prac_resp1_feedback_Stroop);
    prac_feedback_StroopComponents.push(prac_resp2_feedback_Stroop);
    prac_feedback_StroopComponents.push(prac_feedback_text_Stroop);
    prac_feedback_StroopComponents.push(prac_feedback_text2_Stroop);
    prac_feedback_StroopComponents.push(prac_feedback1_Stroop);
    prac_feedback_StroopComponents.push(prac_feedback2_Stroop);
    prac_feedback_StroopComponents.push(prac_score_heading3_Stroop);
    prac_feedback_StroopComponents.push(prac_score_value3_Stroop);
    prac_feedback_StroopComponents.push(prac_time_remaining3_Stroop);
    
    prac_feedback_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_feedback_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_feedback_Stroop' ---
    // get current time
    t = prac_feedback_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from prac_timer3_Stroop
    if (trialClock.getTime() > prac_time) {
        continueRoutine = false;
        practice_loop_Stroop.finished = true;
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / prac_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *prac_stim_feedback_Stroop* updates
    if (t >= 0.0 && prac_stim_feedback_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_stim_feedback_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_stim_feedback_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_stim_feedback_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_stim_feedback_Stroop is active this frame...
    if (prac_stim_feedback_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_stim_feedback_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_stim_feedback_Stroop.tStop = t;  // not accounting for scr refresh
      prac_stim_feedback_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_stim_feedback_Stroop.status = PsychoJS.Status.FINISHED;
      prac_stim_feedback_Stroop.setAutoDraw(false);
    }
    
    
    // *prac_resp1_feedback_Stroop* updates
    if (t >= 0.0 && prac_resp1_feedback_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp1_feedback_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_resp1_feedback_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_resp1_feedback_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_resp1_feedback_Stroop is active this frame...
    if (prac_resp1_feedback_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_resp1_feedback_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_resp1_feedback_Stroop.tStop = t;  // not accounting for scr refresh
      prac_resp1_feedback_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_resp1_feedback_Stroop.status = PsychoJS.Status.FINISHED;
      prac_resp1_feedback_Stroop.setAutoDraw(false);
    }
    
    
    // *prac_resp2_feedback_Stroop* updates
    if (t >= 0.0 && prac_resp2_feedback_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp2_feedback_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_resp2_feedback_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_resp2_feedback_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_resp2_feedback_Stroop is active this frame...
    if (prac_resp2_feedback_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_resp2_feedback_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_resp2_feedback_Stroop.tStop = t;  // not accounting for scr refresh
      prac_resp2_feedback_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_resp2_feedback_Stroop.status = PsychoJS.Status.FINISHED;
      prac_resp2_feedback_Stroop.setAutoDraw(false);
    }
    
    
    // *prac_feedback_text_Stroop* updates
    if (t >= 0.0 && prac_feedback_text_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback_text_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_feedback_text_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_feedback_text_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_feedback_text_Stroop is active this frame...
    if (prac_feedback_text_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback_text_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback_text_Stroop.tStop = t;  // not accounting for scr refresh
      prac_feedback_text_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback_text_Stroop.status = PsychoJS.Status.FINISHED;
      prac_feedback_text_Stroop.setAutoDraw(false);
    }
    
    
    // *prac_feedback_text2_Stroop* updates
    if (t >= 0.0 && prac_feedback_text2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback_text2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_feedback_text2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_feedback_text2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_feedback_text2_Stroop is active this frame...
    if (prac_feedback_text2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback_text2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback_text2_Stroop.tStop = t;  // not accounting for scr refresh
      prac_feedback_text2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback_text2_Stroop.status = PsychoJS.Status.FINISHED;
      prac_feedback_text2_Stroop.setAutoDraw(false);
    }
    
    
    // *prac_feedback1_Stroop* updates
    if (t >= 0.0 && prac_feedback1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback1_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_feedback1_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_feedback1_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_feedback1_Stroop is active this frame...
    if (prac_feedback1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback1_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback1_Stroop.tStop = t;  // not accounting for scr refresh
      prac_feedback1_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback1_Stroop.status = PsychoJS.Status.FINISHED;
      prac_feedback1_Stroop.setAutoDraw(false);
    }
    
    
    // *prac_feedback2_Stroop* updates
    if (t >= 0.0 && prac_feedback2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_feedback2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_feedback2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_feedback2_Stroop is active this frame...
    if (prac_feedback2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback2_Stroop.tStop = t;  // not accounting for scr refresh
      prac_feedback2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback2_Stroop.status = PsychoJS.Status.FINISHED;
      prac_feedback2_Stroop.setAutoDraw(false);
    }
    
    
    // *prac_score_heading3_Stroop* updates
    if (t >= 0.0 && prac_score_heading3_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_heading3_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_score_heading3_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_score_heading3_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_score_heading3_Stroop is active this frame...
    if (prac_score_heading3_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_heading3_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_heading3_Stroop.tStop = t;  // not accounting for scr refresh
      prac_score_heading3_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_heading3_Stroop.status = PsychoJS.Status.FINISHED;
      prac_score_heading3_Stroop.setAutoDraw(false);
    }
    
    
    // *prac_score_value3_Stroop* updates
    if (t >= 0.0 && prac_score_value3_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_value3_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_score_value3_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_score_value3_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_score_value3_Stroop is active this frame...
    if (prac_score_value3_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_value3_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_value3_Stroop.tStop = t;  // not accounting for scr refresh
      prac_score_value3_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_value3_Stroop.status = PsychoJS.Status.FINISHED;
      prac_score_value3_Stroop.setAutoDraw(false);
    }
    
    
    // *prac_time_remaining3_Stroop* updates
    if (t >= 0 && prac_time_remaining3_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      prac_time_remaining3_Stroop.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      prac_time_remaining3_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_time_remaining3_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_time_remaining3_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_time_remaining3_Stroop is active this frame...
    if (prac_time_remaining3_Stroop.status === PsychoJS.Status.STARTED) {
      // update params
      prac_time_remaining3_Stroop.setProgress(timeRemaining, false);
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_time_remaining3_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_time_remaining3_Stroop.tStop = t;  // not accounting for scr refresh
      prac_time_remaining3_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      prac_time_remaining3_Stroop.status = PsychoJS.Status.FINISHED;
      prac_time_remaining3_Stroop.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_feedback_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_feedback_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_feedback_Stroop' ---
    prac_feedback_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from prac_feedback_data_Stroop
    if (((trialClock.getTime() <= prac_time) && (time_out === 0))) {
        psychoJS.experiment.addData("Score", score);
        psychoJS.experiment.addData("ACC", ACC);
        psychoJS.experiment.addData("PRACRIT", "Prac");
        psychoJS.experiment.addData("Task", "Stroop");
    }
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (prac_feedback_StroopMaxDurationReached) {
        prac_feedback_StroopClock.add(prac_feedback_StroopMaxDuration);
    } else {
        prac_feedback_StroopClock.add(1.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var pass_or_fail_StroopMaxDurationReached;
var pass_or_fail_StroopMaxDuration;
var pass_or_fail_StroopComponents;
function pass_or_fail_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'pass_or_fail_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    pass_or_fail_StroopClock.reset();
    routineTimer.reset();
    pass_or_fail_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode4_Stroop
    if ((skipStroop === true)) {
        continueRoutine = false;
    }
    
    // Run 'Begin Routine' code from pass_fail_Stroop
    if ((score >= prac_MinScore)) {
        pass_prac = 1;
        prac_repeat_Stroop.finished = true;
    } else {
        pass_prac = 0;
    }
    
    pass_or_fail_StroopMaxDuration = null
    // keep track of which components have finished
    pass_or_fail_StroopComponents = [];
    
    pass_or_fail_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function pass_or_fail_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'pass_or_fail_Stroop' ---
    // get current time
    t = pass_or_fail_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    pass_or_fail_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function pass_or_fail_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'pass_or_fail_Stroop' ---
    pass_or_fail_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // the Routine "pass_or_fail_Stroop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_failed_StroopMaxDurationReached;
var _prac_failed_key_Stroop_allKeys;
var prac_failed_StroopMaxDuration;
var prac_failed_StroopComponents;
function prac_failed_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_failed_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_failed_StroopClock.reset();
    routineTimer.reset();
    prac_failed_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode5_Stroop
    if ((skipStroop === true)) {
        continueRoutine = false;
    }
    
    // Run 'Begin Routine' code from reset_prac_loop_Stroop
    score = 0;
    Trial = 0;
    
    prac_failed_key_Stroop.keys = undefined;
    prac_failed_key_Stroop.rt = undefined;
    _prac_failed_key_Stroop_allKeys = [];
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((pass_prac == 1));
    maxDurationReached = false
    prac_failed_StroopMaxDuration = null
    // keep track of which components have finished
    prac_failed_StroopComponents = [];
    prac_failed_StroopComponents.push(prac_failed_instructions1_Stroop);
    prac_failed_StroopComponents.push(prac_failed_instructions2_Stroop);
    prac_failed_StroopComponents.push(prac_failed_instructions3_Stroop);
    prac_failed_StroopComponents.push(prac_failed_instructions4_Stroop);
    prac_failed_StroopComponents.push(prac_failed_instructions5_Stroop);
    prac_failed_StroopComponents.push(prac_failed_instructions6_Stroop);
    prac_failed_StroopComponents.push(prac_failed_stim1_Stroop);
    prac_failed_StroopComponents.push(prac_failed_resp1_Stroop);
    prac_failed_StroopComponents.push(prac_failed_resp2_Stroop);
    prac_failed_StroopComponents.push(prac_failed_feedback1_Stroop);
    prac_failed_StroopComponents.push(prac_failed_feedback2_Stroop);
    prac_failed_StroopComponents.push(prac_failed_key_Stroop);
    
    prac_failed_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_failed_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_failed_Stroop' ---
    // get current time
    t = prac_failed_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *prac_failed_instructions1_Stroop* updates
    if (t >= 0.0 && prac_failed_instructions1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions1_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions1_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions1_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions1_Stroop is active this frame...
    if (prac_failed_instructions1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions2_Stroop* updates
    if (t >= 0.0 && prac_failed_instructions2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions2_Stroop is active this frame...
    if (prac_failed_instructions2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions3_Stroop* updates
    if (t >= 0.0 && prac_failed_instructions3_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions3_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions3_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions3_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions3_Stroop is active this frame...
    if (prac_failed_instructions3_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions4_Stroop* updates
    if (t >= 0.0 && prac_failed_instructions4_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions4_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions4_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions4_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions4_Stroop is active this frame...
    if (prac_failed_instructions4_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions5_Stroop* updates
    if (t >= 0.0 && prac_failed_instructions5_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions5_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions5_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions5_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions5_Stroop is active this frame...
    if (prac_failed_instructions5_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions6_Stroop* updates
    if (t >= 0.0 && prac_failed_instructions6_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions6_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions6_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions6_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions6_Stroop is active this frame...
    if (prac_failed_instructions6_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_stim1_Stroop* updates
    if (t >= 0 && prac_failed_stim1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_stim1_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_stim1_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_failed_stim1_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_failed_stim1_Stroop is active this frame...
    if (prac_failed_stim1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_resp1_Stroop* updates
    if (t >= 0.0 && prac_failed_resp1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_resp1_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_resp1_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_failed_resp1_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_failed_resp1_Stroop is active this frame...
    if (prac_failed_resp1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_resp2_Stroop* updates
    if (t >= 0.0 && prac_failed_resp2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_resp2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_resp2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_failed_resp2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_failed_resp2_Stroop is active this frame...
    if (prac_failed_resp2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_feedback1_Stroop* updates
    if (t >= 0.0 && prac_failed_feedback1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_feedback1_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_feedback1_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_failed_feedback1_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_failed_feedback1_Stroop is active this frame...
    if (prac_failed_feedback1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_feedback2_Stroop* updates
    if (t >= 0.0 && prac_failed_feedback2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_feedback2_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_feedback2_Stroop.frameNStart = frameN;  // exact frame index
      
      prac_failed_feedback2_Stroop.setAutoDraw(true);
    }
    
    
    // if prac_failed_feedback2_Stroop is active this frame...
    if (prac_failed_feedback2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_key_Stroop* updates
    if (t >= 3 && prac_failed_key_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_key_Stroop.tStart = t;  // (not accounting for frame time here)
      prac_failed_key_Stroop.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      prac_failed_key_Stroop.clock.reset();
      prac_failed_key_Stroop.start();
    }
    
    // if prac_failed_key_Stroop is active this frame...
    if (prac_failed_key_Stroop.status === PsychoJS.Status.STARTED) {
      let theseKeys = prac_failed_key_Stroop.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _prac_failed_key_Stroop_allKeys = _prac_failed_key_Stroop_allKeys.concat(theseKeys);
      if (_prac_failed_key_Stroop_allKeys.length > 0) {
        prac_failed_key_Stroop.keys = _prac_failed_key_Stroop_allKeys[_prac_failed_key_Stroop_allKeys.length - 1].name;  // just the last key pressed
        prac_failed_key_Stroop.rt = _prac_failed_key_Stroop_allKeys[_prac_failed_key_Stroop_allKeys.length - 1].rt;
        prac_failed_key_Stroop.duration = _prac_failed_key_Stroop_allKeys[_prac_failed_key_Stroop_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_failed_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_failed_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_failed_Stroop' ---
    prac_failed_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    prac_failed_key_Stroop.stop();
    // the Routine "prac_failed_Stroop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_passed_StroopMaxDurationReached;
var _begin_crit_Stroop_allKeys;
var prac_passed_StroopMaxDuration;
var prac_passed_StroopComponents;
function prac_passed_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_passed_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_passed_StroopClock.reset();
    routineTimer.reset();
    prac_passed_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode6_Stroop
    if ((skipStroop === true)) {
        continueRoutine = false;
    }
    
    // Run 'Begin Routine' code from reset_score_Stroop
    score = 0;
    Trial = 0;
    
    begin_crit_Stroop.keys = undefined;
    begin_crit_Stroop.rt = undefined;
    _begin_crit_Stroop_allKeys = [];
    prac_passed_StroopMaxDuration = null
    // keep track of which components have finished
    prac_passed_StroopComponents = [];
    prac_passed_StroopComponents.push(crit_instructions1_Stroop);
    prac_passed_StroopComponents.push(crit_instructions2_Stroop);
    prac_passed_StroopComponents.push(crit_instructions3_Stroop);
    prac_passed_StroopComponents.push(crit_instructions4_Stroop);
    prac_passed_StroopComponents.push(crit_instructions5_Stroop);
    prac_passed_StroopComponents.push(crit_instructions6_Stroop);
    prac_passed_StroopComponents.push(crit_example_stim1_Stroop);
    prac_passed_StroopComponents.push(crit_example_resp1_Stroop);
    prac_passed_StroopComponents.push(crit_example_resp2_Stroop);
    prac_passed_StroopComponents.push(crit_example_feedback1_Stroop);
    prac_passed_StroopComponents.push(crit_example_feedback2_Stroop);
    prac_passed_StroopComponents.push(begin_crit_Stroop);
    
    prac_passed_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_passed_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_passed_Stroop' ---
    // get current time
    t = prac_passed_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *crit_instructions1_Stroop* updates
    if (t >= 0.0 && crit_instructions1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions1_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_instructions1_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_instructions1_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_instructions1_Stroop is active this frame...
    if (crit_instructions1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions2_Stroop* updates
    if (t >= 0.0 && crit_instructions2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions2_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_instructions2_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_instructions2_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_instructions2_Stroop is active this frame...
    if (crit_instructions2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions3_Stroop* updates
    if (t >= 0.0 && crit_instructions3_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions3_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_instructions3_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_instructions3_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_instructions3_Stroop is active this frame...
    if (crit_instructions3_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions4_Stroop* updates
    if (t >= 0.0 && crit_instructions4_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions4_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_instructions4_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_instructions4_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_instructions4_Stroop is active this frame...
    if (crit_instructions4_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions5_Stroop* updates
    if (t >= 0.0 && crit_instructions5_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions5_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_instructions5_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_instructions5_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_instructions5_Stroop is active this frame...
    if (crit_instructions5_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions6_Stroop* updates
    if (t >= 0.0 && crit_instructions6_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions6_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_instructions6_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_instructions6_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_instructions6_Stroop is active this frame...
    if (crit_instructions6_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_stim1_Stroop* updates
    if (t >= 0 && crit_example_stim1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_stim1_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_example_stim1_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_example_stim1_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_example_stim1_Stroop is active this frame...
    if (crit_example_stim1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_resp1_Stroop* updates
    if (t >= 0.0 && crit_example_resp1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_resp1_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_example_resp1_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_example_resp1_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_example_resp1_Stroop is active this frame...
    if (crit_example_resp1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_resp2_Stroop* updates
    if (t >= 0.0 && crit_example_resp2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_resp2_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_example_resp2_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_example_resp2_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_example_resp2_Stroop is active this frame...
    if (crit_example_resp2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_feedback1_Stroop* updates
    if (t >= 0.0 && crit_example_feedback1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_feedback1_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_example_feedback1_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_example_feedback1_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_example_feedback1_Stroop is active this frame...
    if (crit_example_feedback1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_feedback2_Stroop* updates
    if (t >= 0.0 && crit_example_feedback2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_feedback2_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_example_feedback2_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_example_feedback2_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_example_feedback2_Stroop is active this frame...
    if (crit_example_feedback2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *begin_crit_Stroop* updates
    if (t >= 3 && begin_crit_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      begin_crit_Stroop.tStart = t;  // (not accounting for frame time here)
      begin_crit_Stroop.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      begin_crit_Stroop.clock.reset();
      begin_crit_Stroop.start();
    }
    
    // if begin_crit_Stroop is active this frame...
    if (begin_crit_Stroop.status === PsychoJS.Status.STARTED) {
      let theseKeys = begin_crit_Stroop.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _begin_crit_Stroop_allKeys = _begin_crit_Stroop_allKeys.concat(theseKeys);
      if (_begin_crit_Stroop_allKeys.length > 0) {
        begin_crit_Stroop.keys = _begin_crit_Stroop_allKeys[_begin_crit_Stroop_allKeys.length - 1].name;  // just the last key pressed
        begin_crit_Stroop.rt = _begin_crit_Stroop_allKeys[_begin_crit_Stroop_allKeys.length - 1].rt;
        begin_crit_Stroop.duration = _begin_crit_Stroop_allKeys[_begin_crit_Stroop_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_passed_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_passed_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_passed_Stroop' ---
    prac_passed_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    begin_crit_Stroop.stop();
    // the Routine "prac_passed_Stroop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var crit_countdown_StroopMaxDurationReached;
var crit_countdown_StroopMaxDuration;
var crit_countdown_StroopComponents;
function crit_countdown_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'crit_countdown_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    crit_countdown_StroopClock.reset(routineTimer.getTime());
    routineTimer.add(3.000000);
    crit_countdown_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode7_Stroop
    if ((skipStroop === true)) {
        continueRoutine = false;
    }
    
    crit_countdown_StroopMaxDuration = null
    // keep track of which components have finished
    crit_countdown_StroopComponents = [];
    crit_countdown_StroopComponents.push(critCount3_Stroop);
    crit_countdown_StroopComponents.push(critCount2_Stroop);
    crit_countdown_StroopComponents.push(critCount1_Stroop);
    crit_countdown_StroopComponents.push(critCount_heading_Stroop);
    
    crit_countdown_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function crit_countdown_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'crit_countdown_Stroop' ---
    // get current time
    t = crit_countdown_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *critCount3_Stroop* updates
    if (t >= 0.0 && critCount3_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount3_Stroop.tStart = t;  // (not accounting for frame time here)
      critCount3_Stroop.frameNStart = frameN;  // exact frame index
      
      critCount3_Stroop.setAutoDraw(true);
    }
    
    
    // if critCount3_Stroop is active this frame...
    if (critCount3_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount3_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount3_Stroop.tStop = t;  // not accounting for scr refresh
      critCount3_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      critCount3_Stroop.status = PsychoJS.Status.FINISHED;
      critCount3_Stroop.setAutoDraw(false);
    }
    
    
    // *critCount2_Stroop* updates
    if (t >= 1.0 && critCount2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount2_Stroop.tStart = t;  // (not accounting for frame time here)
      critCount2_Stroop.frameNStart = frameN;  // exact frame index
      
      critCount2_Stroop.setAutoDraw(true);
    }
    
    
    // if critCount2_Stroop is active this frame...
    if (critCount2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 1.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount2_Stroop.tStop = t;  // not accounting for scr refresh
      critCount2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      critCount2_Stroop.status = PsychoJS.Status.FINISHED;
      critCount2_Stroop.setAutoDraw(false);
    }
    
    
    // *critCount1_Stroop* updates
    if (t >= 2 && critCount1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount1_Stroop.tStart = t;  // (not accounting for frame time here)
      critCount1_Stroop.frameNStart = frameN;  // exact frame index
      
      critCount1_Stroop.setAutoDraw(true);
    }
    
    
    // if critCount1_Stroop is active this frame...
    if (critCount1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 2 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount1_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount1_Stroop.tStop = t;  // not accounting for scr refresh
      critCount1_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      critCount1_Stroop.status = PsychoJS.Status.FINISHED;
      critCount1_Stroop.setAutoDraw(false);
    }
    
    
    // *critCount_heading_Stroop* updates
    if (t >= 0.0 && critCount_heading_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount_heading_Stroop.tStart = t;  // (not accounting for frame time here)
      critCount_heading_Stroop.frameNStart = frameN;  // exact frame index
      
      critCount_heading_Stroop.setAutoDraw(true);
    }
    
    
    // if critCount_heading_Stroop is active this frame...
    if (critCount_heading_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount_heading_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount_heading_Stroop.tStop = t;  // not accounting for scr refresh
      critCount_heading_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      critCount_heading_Stroop.status = PsychoJS.Status.FINISHED;
      critCount_heading_Stroop.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    crit_countdown_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function crit_countdown_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'crit_countdown_Stroop' ---
    crit_countdown_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from trialClock2_Stroop
    trialClock.reset();
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (crit_countdown_StroopMaxDurationReached) {
        crit_countdown_StroopClock.add(crit_countdown_StroopMaxDuration);
    } else {
        crit_countdown_StroopClock.add(3.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var crit_trials_StroopMaxDurationReached;
var _crit_resp_Stroop_allKeys;
var crit_trials_StroopMaxDuration;
var crit_trials_StroopComponents;
function crit_trials_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'crit_trials_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    crit_trials_StroopClock.reset();
    routineTimer.reset();
    crit_trials_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode8_Stroop
    if ((skipStroop === true)) {
        critical_loop_Stroop.finished = true;
        continueRoutine = false;
    }
    
    crit_stim_image_Stroop.setImage(stim);
    crit_resp1_image_Stroop.setImage(resp1);
    crit_resp2_image_Stroop.setImage(resp2);
    crit_resp_Stroop.keys = undefined;
    crit_resp_Stroop.rt = undefined;
    _crit_resp_Stroop_allKeys = [];
    crit_score_value_Stroop.setText(score);
    crit_trials_StroopMaxDuration = null
    // keep track of which components have finished
    crit_trials_StroopComponents = [];
    crit_trials_StroopComponents.push(crit_stim_image_Stroop);
    crit_trials_StroopComponents.push(crit_resp1_image_Stroop);
    crit_trials_StroopComponents.push(crit_resp2_image_Stroop);
    crit_trials_StroopComponents.push(crit_resp_Stroop);
    crit_trials_StroopComponents.push(crit_score_heading_Stroop);
    crit_trials_StroopComponents.push(crit_score_value_Stroop);
    crit_trials_StroopComponents.push(crit_time_remaining1_Stroop);
    
    crit_trials_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function crit_trials_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'crit_trials_Stroop' ---
    // get current time
    t = crit_trials_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from crit_timer_Stroop
    if (trialClock.getTime() > crit_time) {
        continueRoutine = false; // stops current routine
        critical_loop_Stroop.finished = true;  // ends the loop
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / crit_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *crit_stim_image_Stroop* updates
    if (t >= 0.0 && crit_stim_image_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_stim_image_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_stim_image_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_stim_image_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_stim_image_Stroop is active this frame...
    if (crit_stim_image_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_resp1_image_Stroop* updates
    if (t >= 0.0 && crit_resp1_image_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp1_image_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_resp1_image_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_resp1_image_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_resp1_image_Stroop is active this frame...
    if (crit_resp1_image_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_resp2_image_Stroop* updates
    if (t >= 0.0 && crit_resp2_image_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp2_image_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_resp2_image_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_resp2_image_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_resp2_image_Stroop is active this frame...
    if (crit_resp2_image_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_resp_Stroop* updates
    if (t >= 0.0 && crit_resp_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_resp_Stroop.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      crit_resp_Stroop.clock.reset();
      crit_resp_Stroop.start();
    }
    
    // if crit_resp_Stroop is active this frame...
    if (crit_resp_Stroop.status === PsychoJS.Status.STARTED) {
      let theseKeys = crit_resp_Stroop.getKeys({
        keyList: typeof ['q','p'] === 'string' ? [['q','p']] : ['q','p'], 
        waitRelease: false
      });
      _crit_resp_Stroop_allKeys = _crit_resp_Stroop_allKeys.concat(theseKeys);
      if (_crit_resp_Stroop_allKeys.length > 0) {
        crit_resp_Stroop.keys = _crit_resp_Stroop_allKeys[_crit_resp_Stroop_allKeys.length - 1].name;  // just the last key pressed
        crit_resp_Stroop.rt = _crit_resp_Stroop_allKeys[_crit_resp_Stroop_allKeys.length - 1].rt;
        crit_resp_Stroop.duration = _crit_resp_Stroop_allKeys[_crit_resp_Stroop_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    
    // *crit_score_heading_Stroop* updates
    if (t >= 0.0 && crit_score_heading_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_heading_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_score_heading_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_score_heading_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_score_heading_Stroop is active this frame...
    if (crit_score_heading_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_score_value_Stroop* updates
    if (t >= 0.0 && crit_score_value_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_value_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_score_value_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_score_value_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_score_value_Stroop is active this frame...
    if (crit_score_value_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_time_remaining1_Stroop* updates
    if (t >= 0 && crit_time_remaining1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      crit_time_remaining1_Stroop.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      crit_time_remaining1_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_time_remaining1_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_time_remaining1_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_time_remaining1_Stroop is active this frame...
    if (crit_time_remaining1_Stroop.status === PsychoJS.Status.STARTED) {
      // update params
      crit_time_remaining1_Stroop.setProgress(timeRemaining, false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    crit_trials_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function crit_trials_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'crit_trials_Stroop' ---
    crit_trials_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    crit_resp_Stroop.stop();
    // the Routine "crit_trials_Stroop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var crit_feedback_StroopMaxDurationReached;
var crit_feedback_StroopMaxDuration;
var crit_feedback_StroopComponents;
function crit_feedback_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'crit_feedback_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    crit_feedback_StroopClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    crit_feedback_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    crit_stim_feedback_Stroop.setImage(stim);
    crit_resp1_feedback_Stroop.setImage(resp1);
    crit_resp2_feedback_Stroop.setImage(resp2);
    // Run 'Begin Routine' code from crit_feedback_data_Stroop
    RESP = crit_resp_Stroop.keys;
    RT = crit_resp_Stroop.rt;
    Trial += 1;
    if ((trialClock.getTime() <= crit_time)) {
        if ((RESP === CRESP)) {
            ACC = 1;
            feedback_txt = "Correct!";
            score += 1;
            score_feedback = "Score +1";
            correct_sound.setVolume(1);
            correct_sound.play();
        } else {
            ACC = 0;
            feedback_txt = "Incorrect!";
            score -= 1;
            score_feedback = "Score -1";
            incorrect_sound.setVolume(1);
            incorrect_sound.play();
        }
    }
    if ((trialClock.getTime() <= crit_time)) {
        psychoJS.experiment.addData("Trial", Trial);
        psychoJS.experiment.addData("RESP", RESP);
        psychoJS.experiment.addData("RT", RT);
        psychoJS.experiment.addData("Score", score);
        psychoJS.experiment.addData("ACC", ACC);
        psychoJS.experiment.addData("PRACRIT", "Crit");
        psychoJS.experiment.addData("Task", "Stroop");
    }
    
    crit_feedback_text1_Stroop.setText(feedback_txt);
    crit_feedback_text2_Stroop.setText(score_feedback);
    crit_feedback1_Stroop.setImage(feedback1);
    crit_feedback2_Stroop.setImage(feedback2);
    crit_score_value2_Stroop.setText(score);
    crit_feedback_StroopMaxDuration = null
    // keep track of which components have finished
    crit_feedback_StroopComponents = [];
    crit_feedback_StroopComponents.push(crit_stim_feedback_Stroop);
    crit_feedback_StroopComponents.push(crit_resp1_feedback_Stroop);
    crit_feedback_StroopComponents.push(crit_resp2_feedback_Stroop);
    crit_feedback_StroopComponents.push(crit_feedback_text1_Stroop);
    crit_feedback_StroopComponents.push(crit_feedback_text2_Stroop);
    crit_feedback_StroopComponents.push(crit_feedback1_Stroop);
    crit_feedback_StroopComponents.push(crit_feedback2_Stroop);
    crit_feedback_StroopComponents.push(crit_score_heading2_Stroop);
    crit_feedback_StroopComponents.push(crit_score_value2_Stroop);
    crit_feedback_StroopComponents.push(crit_time_remaining2_Stroop);
    
    crit_feedback_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function crit_feedback_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'crit_feedback_Stroop' ---
    // get current time
    t = crit_feedback_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from crit_timer2_Stroop
    if (trialClock.getTime() > crit_time) {
        continueRoutine = false; // stops current routine
        critical_loop_Stroop.finished = true;  // ends the loop
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / crit_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *crit_stim_feedback_Stroop* updates
    if (t >= 0.0 && crit_stim_feedback_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_stim_feedback_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_stim_feedback_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_stim_feedback_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_stim_feedback_Stroop is active this frame...
    if (crit_stim_feedback_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_stim_feedback_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_stim_feedback_Stroop.tStop = t;  // not accounting for scr refresh
      crit_stim_feedback_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      crit_stim_feedback_Stroop.status = PsychoJS.Status.FINISHED;
      crit_stim_feedback_Stroop.setAutoDraw(false);
    }
    
    
    // *crit_resp1_feedback_Stroop* updates
    if (t >= 0.0 && crit_resp1_feedback_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp1_feedback_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_resp1_feedback_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_resp1_feedback_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_resp1_feedback_Stroop is active this frame...
    if (crit_resp1_feedback_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_resp1_feedback_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_resp1_feedback_Stroop.tStop = t;  // not accounting for scr refresh
      crit_resp1_feedback_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      crit_resp1_feedback_Stroop.status = PsychoJS.Status.FINISHED;
      crit_resp1_feedback_Stroop.setAutoDraw(false);
    }
    
    
    // *crit_resp2_feedback_Stroop* updates
    if (t >= 0.0 && crit_resp2_feedback_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp2_feedback_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_resp2_feedback_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_resp2_feedback_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_resp2_feedback_Stroop is active this frame...
    if (crit_resp2_feedback_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_resp2_feedback_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_resp2_feedback_Stroop.tStop = t;  // not accounting for scr refresh
      crit_resp2_feedback_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      crit_resp2_feedback_Stroop.status = PsychoJS.Status.FINISHED;
      crit_resp2_feedback_Stroop.setAutoDraw(false);
    }
    
    
    // *crit_feedback_text1_Stroop* updates
    if (t >= 0.0 && crit_feedback_text1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback_text1_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_feedback_text1_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_feedback_text1_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_feedback_text1_Stroop is active this frame...
    if (crit_feedback_text1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback_text1_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback_text1_Stroop.tStop = t;  // not accounting for scr refresh
      crit_feedback_text1_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback_text1_Stroop.status = PsychoJS.Status.FINISHED;
      crit_feedback_text1_Stroop.setAutoDraw(false);
    }
    
    
    // *crit_feedback_text2_Stroop* updates
    if (t >= 0.0 && crit_feedback_text2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback_text2_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_feedback_text2_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_feedback_text2_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_feedback_text2_Stroop is active this frame...
    if (crit_feedback_text2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback_text2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback_text2_Stroop.tStop = t;  // not accounting for scr refresh
      crit_feedback_text2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback_text2_Stroop.status = PsychoJS.Status.FINISHED;
      crit_feedback_text2_Stroop.setAutoDraw(false);
    }
    
    
    // *crit_feedback1_Stroop* updates
    if (t >= 0.0 && crit_feedback1_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback1_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_feedback1_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_feedback1_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_feedback1_Stroop is active this frame...
    if (crit_feedback1_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback1_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback1_Stroop.tStop = t;  // not accounting for scr refresh
      crit_feedback1_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback1_Stroop.status = PsychoJS.Status.FINISHED;
      crit_feedback1_Stroop.setAutoDraw(false);
    }
    
    
    // *crit_feedback2_Stroop* updates
    if (t >= 0.0 && crit_feedback2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback2_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_feedback2_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_feedback2_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_feedback2_Stroop is active this frame...
    if (crit_feedback2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback2_Stroop.tStop = t;  // not accounting for scr refresh
      crit_feedback2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback2_Stroop.status = PsychoJS.Status.FINISHED;
      crit_feedback2_Stroop.setAutoDraw(false);
    }
    
    
    // *crit_score_heading2_Stroop* updates
    if (t >= 0.0 && crit_score_heading2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_heading2_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_score_heading2_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_score_heading2_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_score_heading2_Stroop is active this frame...
    if (crit_score_heading2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_score_heading2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_score_heading2_Stroop.tStop = t;  // not accounting for scr refresh
      crit_score_heading2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      crit_score_heading2_Stroop.status = PsychoJS.Status.FINISHED;
      crit_score_heading2_Stroop.setAutoDraw(false);
    }
    
    
    // *crit_score_value2_Stroop* updates
    if (t >= 0.0 && crit_score_value2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_value2_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_score_value2_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_score_value2_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_score_value2_Stroop is active this frame...
    if (crit_score_value2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_score_value2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_score_value2_Stroop.tStop = t;  // not accounting for scr refresh
      crit_score_value2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      crit_score_value2_Stroop.status = PsychoJS.Status.FINISHED;
      crit_score_value2_Stroop.setAutoDraw(false);
    }
    
    
    // *crit_time_remaining2_Stroop* updates
    if (t >= 0 && crit_time_remaining2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      crit_time_remaining2_Stroop.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      crit_time_remaining2_Stroop.tStart = t;  // (not accounting for frame time here)
      crit_time_remaining2_Stroop.frameNStart = frameN;  // exact frame index
      
      crit_time_remaining2_Stroop.setAutoDraw(true);
    }
    
    
    // if crit_time_remaining2_Stroop is active this frame...
    if (crit_time_remaining2_Stroop.status === PsychoJS.Status.STARTED) {
      // update params
      crit_time_remaining2_Stroop.setProgress(timeRemaining, false);
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_time_remaining2_Stroop.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_time_remaining2_Stroop.tStop = t;  // not accounting for scr refresh
      crit_time_remaining2_Stroop.frameNStop = frameN;  // exact frame index
      // update status
      crit_time_remaining2_Stroop.status = PsychoJS.Status.FINISHED;
      crit_time_remaining2_Stroop.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    crit_feedback_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function crit_feedback_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'crit_feedback_Stroop' ---
    crit_feedback_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from crit_feedback_data_Stroop
    if ((trialClock.getTime() <= crit_time)) {
        if (ACC) {
            if ((trial_type === "Fully_Congruent")) {
                Fully_Congruent_Correct += 1;
            }
            if ((trial_type === "Fully_Incongruent")) {
                Fully_Incongruent_Correct += 1;
            }
            if ((trial_type === "StimCongruent_RespIncongruent")) {
                StimCongruent_RespIncongruent_Correct += 1;
            }
            if ((trial_type === "StimIncongruent_RespCongruent")) {
                StimIncongruent_RespCongruent_Correct += 1;
            }
        } else {
            if ((! ACC)) {
                if ((trial_type === "Fully_Congruent")) {
                    Fully_Congruent_Incorrect += 1;
                }
                if ((trial_type === "Fully_Incongruent")) {
                    Fully_Incongruent_Incorrect += 1;
                }
                if ((trial_type === "StimCongruent_RespIncongruent")) {
                    StimCongruent_RespIncongruent_Incorrect += 1;
                }
                if ((trial_type === "StimIncongruent_RespCongruent")) {
                    StimIncongruent_RespCongruent_Incorrect += 1;
                }
            }
        }
    }
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (crit_feedback_StroopMaxDurationReached) {
        crit_feedback_StroopClock.add(crit_feedback_StroopMaxDuration);
    } else {
        crit_feedback_StroopClock.add(1.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var finished_StroopMaxDurationReached;
var total_correct;
var total_incorrect;
var CompletionTime;
var _begin_Flanker_allKeys;
var finished_StroopMaxDuration;
var finished_StroopComponents;
function finished_StroopRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'finished_Stroop' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    finished_StroopClock.reset();
    routineTimer.reset();
    finished_StroopMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode9_Stroop
    if ((skipStroop === true)) {
        continueRoutine = false;
    }
    
    final_score_vlaue_Stroop.setText(score);
    // Run 'Begin Routine' code from save_final_data_Stroop
    psychoJS.experiment.addData("Fully Congruent Correct", Fully_Congruent_Correct);
    psychoJS.experiment.addData("Fully Congruent Incorrect", Fully_Congruent_Incorrect);
    psychoJS.experiment.addData("Fully Incongruent Correct", Fully_Incongruent_Correct);
    psychoJS.experiment.addData("Fully Incongruent Incorrect", Fully_Incongruent_Incorrect);
    psychoJS.experiment.addData("StimCongruent RespIncongruent Correct", StimCongruent_RespIncongruent_Correct);
    psychoJS.experiment.addData("StimCongruent RespIncongruent Incorrect", StimCongruent_RespIncongruent_Incorrect);
    psychoJS.experiment.addData("StimIncongruent RespCongruent Correct", StimIncongruent_RespCongruent_Correct);
    psychoJS.experiment.addData("StimIncongruent RespCongruent Incorrect", StimIncongruent_RespCongruent_Incorrect);
    total_correct = (((Fully_Congruent_Correct + Fully_Incongruent_Correct) + StimCongruent_RespIncongruent_Correct) + StimIncongruent_RespCongruent_Correct);
    total_incorrect = (((Fully_Congruent_Incorrect + Fully_Incongruent_Incorrect) + StimCongruent_RespIncongruent_Incorrect) + StimIncongruent_RespCongruent_Incorrect);
    psychoJS.experiment.addData("Total Correct", total_correct);
    psychoJS.experiment.addData("Total Incorrect", total_incorrect);
    psychoJS.experiment.addData("Final Score", score);
    psychoJS.experiment.addData("PracRepeats", PracRepeats);
    CompletionTime = (runningClock.getTime() / 60);
    psychoJS.experiment.addData("Completion Time", CompletionTime);
    psychoJS.experiment.addData("Task", "Stroop");
    
    begin_Flanker.keys = undefined;
    begin_Flanker.rt = undefined;
    _begin_Flanker_allKeys = [];
    finished_StroopMaxDuration = null
    // keep track of which components have finished
    finished_StroopComponents = [];
    finished_StroopComponents.push(finished_text_Stroop);
    finished_StroopComponents.push(finished_text2_Stroop);
    finished_StroopComponents.push(final_score_Stroop);
    finished_StroopComponents.push(final_score_vlaue_Stroop);
    finished_StroopComponents.push(begin_Flanker);
    
    finished_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function finished_StroopRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'finished_Stroop' ---
    // get current time
    t = finished_StroopClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *finished_text_Stroop* updates
    if (t >= 0.0 && finished_text_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      finished_text_Stroop.tStart = t;  // (not accounting for frame time here)
      finished_text_Stroop.frameNStart = frameN;  // exact frame index
      
      finished_text_Stroop.setAutoDraw(true);
    }
    
    
    // if finished_text_Stroop is active this frame...
    if (finished_text_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *finished_text2_Stroop* updates
    if (t >= 0.0 && finished_text2_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      finished_text2_Stroop.tStart = t;  // (not accounting for frame time here)
      finished_text2_Stroop.frameNStart = frameN;  // exact frame index
      
      finished_text2_Stroop.setAutoDraw(true);
    }
    
    
    // if finished_text2_Stroop is active this frame...
    if (finished_text2_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *final_score_Stroop* updates
    if (t >= 0.0 && final_score_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      final_score_Stroop.tStart = t;  // (not accounting for frame time here)
      final_score_Stroop.frameNStart = frameN;  // exact frame index
      
      final_score_Stroop.setAutoDraw(true);
    }
    
    
    // if final_score_Stroop is active this frame...
    if (final_score_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *final_score_vlaue_Stroop* updates
    if (t >= 0.0 && final_score_vlaue_Stroop.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      final_score_vlaue_Stroop.tStart = t;  // (not accounting for frame time here)
      final_score_vlaue_Stroop.frameNStart = frameN;  // exact frame index
      
      final_score_vlaue_Stroop.setAutoDraw(true);
    }
    
    
    // if final_score_vlaue_Stroop is active this frame...
    if (final_score_vlaue_Stroop.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *begin_Flanker* updates
    if (t >= 0.5 && begin_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      begin_Flanker.tStart = t;  // (not accounting for frame time here)
      begin_Flanker.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      begin_Flanker.clock.reset();
      begin_Flanker.start();
    }
    
    // if begin_Flanker is active this frame...
    if (begin_Flanker.status === PsychoJS.Status.STARTED) {
      let theseKeys = begin_Flanker.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _begin_Flanker_allKeys = _begin_Flanker_allKeys.concat(theseKeys);
      if (_begin_Flanker_allKeys.length > 0) {
        begin_Flanker.keys = _begin_Flanker_allKeys[_begin_Flanker_allKeys.length - 1].name;  // just the last key pressed
        begin_Flanker.rt = _begin_Flanker_allKeys[_begin_Flanker_allKeys.length - 1].rt;
        begin_Flanker.duration = _begin_Flanker_allKeys[_begin_Flanker_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    finished_StroopComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function finished_StroopRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'finished_Stroop' ---
    finished_StroopComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from save_final_data_Stroop
    Trial = 0;
    ACC = 0;
    score = 0;
    pass_prac = 0;
    time_out = 0;
    Fully_Congruent_Correct = 0;
    Fully_Incongruent_Correct = 0;
    StimCongruent_RespIncongruent_Correct = 0;
    StimIncongruent_RespCongruent_Correct = 0;
    Fully_Congruent_Incorrect = 0;
    Fully_Incongruent_Incorrect = 0;
    StimCongruent_RespIncongruent_Incorrect = 0;
    StimIncongruent_RespCongruent_Incorrect = 0;
    PracRepeats = 0;
    
    begin_Flanker.stop();
    // the Routine "finished_Stroop" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_instructions_FlankerMaxDurationReached;
var _begin_prac_Flanker_allKeys;
var prac_instructions_FlankerMaxDuration;
var prac_instructions_FlankerComponents;
function prac_instructions_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_instructions_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_instructions_FlankerClock.reset();
    routineTimer.reset();
    prac_instructions_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode1_Flanker
    if ((skipFlanker === true)) {
        continueRoutine = false;
    }
    
    begin_prac_Flanker.keys = undefined;
    begin_prac_Flanker.rt = undefined;
    _begin_prac_Flanker_allKeys = [];
    // Run 'Begin Routine' code from runningClock_Flanker
    runningClock.reset();
    
    prac_instructions_FlankerMaxDuration = null
    // keep track of which components have finished
    prac_instructions_FlankerComponents = [];
    prac_instructions_FlankerComponents.push(prac_instructions1_Flanker);
    prac_instructions_FlankerComponents.push(prac_instructions2_Flanker);
    prac_instructions_FlankerComponents.push(prac_instructions3_Flanker);
    prac_instructions_FlankerComponents.push(prac_instructions4_Flanker);
    prac_instructions_FlankerComponents.push(prac_instructions5_Flanker);
    prac_instructions_FlankerComponents.push(prac_instructions6_Flanker);
    prac_instructions_FlankerComponents.push(prac_example_stim1_Flanker);
    prac_instructions_FlankerComponents.push(prac_example_resp1_Flanker);
    prac_instructions_FlankerComponents.push(prac_example_resp2_Flanker);
    prac_instructions_FlankerComponents.push(prac_example_feedback1_Flanker);
    prac_instructions_FlankerComponents.push(prac_example_feedback2_Flanker);
    prac_instructions_FlankerComponents.push(begin_prac_Flanker);
    
    prac_instructions_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_instructions_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_instructions_Flanker' ---
    // get current time
    t = prac_instructions_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *prac_instructions1_Flanker* updates
    if (t >= 0.0 && prac_instructions1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions1_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_instructions1_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_instructions1_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_instructions1_Flanker is active this frame...
    if (prac_instructions1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions2_Flanker* updates
    if (t >= 0.0 && prac_instructions2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_instructions2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_instructions2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_instructions2_Flanker is active this frame...
    if (prac_instructions2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions3_Flanker* updates
    if (t >= 0.0 && prac_instructions3_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions3_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_instructions3_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_instructions3_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_instructions3_Flanker is active this frame...
    if (prac_instructions3_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions4_Flanker* updates
    if (t >= 0.0 && prac_instructions4_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions4_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_instructions4_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_instructions4_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_instructions4_Flanker is active this frame...
    if (prac_instructions4_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions5_Flanker* updates
    if (t >= 0.0 && prac_instructions5_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions5_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_instructions5_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_instructions5_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_instructions5_Flanker is active this frame...
    if (prac_instructions5_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions6_Flanker* updates
    if (t >= 0.0 && prac_instructions6_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions6_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_instructions6_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_instructions6_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_instructions6_Flanker is active this frame...
    if (prac_instructions6_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_stim1_Flanker* updates
    if (t >= 0 && prac_example_stim1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_stim1_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_example_stim1_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_example_stim1_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_example_stim1_Flanker is active this frame...
    if (prac_example_stim1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_resp1_Flanker* updates
    if (t >= 0.0 && prac_example_resp1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_resp1_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_example_resp1_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_example_resp1_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_example_resp1_Flanker is active this frame...
    if (prac_example_resp1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_resp2_Flanker* updates
    if (t >= 0.0 && prac_example_resp2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_resp2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_example_resp2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_example_resp2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_example_resp2_Flanker is active this frame...
    if (prac_example_resp2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_feedback1_Flanker* updates
    if (t >= 0.0 && prac_example_feedback1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_feedback1_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_example_feedback1_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_example_feedback1_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_example_feedback1_Flanker is active this frame...
    if (prac_example_feedback1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_feedback2_Flanker* updates
    if (t >= 0.0 && prac_example_feedback2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_feedback2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_example_feedback2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_example_feedback2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_example_feedback2_Flanker is active this frame...
    if (prac_example_feedback2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *begin_prac_Flanker* updates
    if (t >= 3 && begin_prac_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      begin_prac_Flanker.tStart = t;  // (not accounting for frame time here)
      begin_prac_Flanker.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      begin_prac_Flanker.clock.reset();
      begin_prac_Flanker.start();
    }
    
    // if begin_prac_Flanker is active this frame...
    if (begin_prac_Flanker.status === PsychoJS.Status.STARTED) {
      let theseKeys = begin_prac_Flanker.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _begin_prac_Flanker_allKeys = _begin_prac_Flanker_allKeys.concat(theseKeys);
      if (_begin_prac_Flanker_allKeys.length > 0) {
        begin_prac_Flanker.keys = _begin_prac_Flanker_allKeys[_begin_prac_Flanker_allKeys.length - 1].name;  // just the last key pressed
        begin_prac_Flanker.rt = _begin_prac_Flanker_allKeys[_begin_prac_Flanker_allKeys.length - 1].rt;
        begin_prac_Flanker.duration = _begin_prac_Flanker_allKeys[_begin_prac_Flanker_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_instructions_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_instructions_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_instructions_Flanker' ---
    prac_instructions_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    begin_prac_Flanker.stop();
    // the Routine "prac_instructions_Flanker" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_countdown_FlankerMaxDurationReached;
var prac_countdown_FlankerMaxDuration;
var prac_countdown_FlankerComponents;
function prac_countdown_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_countdown_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_countdown_FlankerClock.reset(routineTimer.getTime());
    routineTimer.add(3.000000);
    prac_countdown_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode2_Flanker
    if ((skipFlanker === true)) {
        prac_repeat_Flanker.finished = true;
        continueRoutine = false;
    }
    
    // Run 'Begin Routine' code from TrackPracReps_Flanker
    PracRepeats += 1;
    
    prac_countdown_FlankerMaxDuration = null
    // keep track of which components have finished
    prac_countdown_FlankerComponents = [];
    prac_countdown_FlankerComponents.push(pracCount3_Flanker);
    prac_countdown_FlankerComponents.push(pracCount2_Flanker);
    prac_countdown_FlankerComponents.push(pracCount1_Flanker);
    prac_countdown_FlankerComponents.push(pracCount_heading_Flanker);
    
    prac_countdown_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_countdown_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_countdown_Flanker' ---
    // get current time
    t = prac_countdown_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *pracCount3_Flanker* updates
    if (t >= 0.0 && pracCount3_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount3_Flanker.tStart = t;  // (not accounting for frame time here)
      pracCount3_Flanker.frameNStart = frameN;  // exact frame index
      
      pracCount3_Flanker.setAutoDraw(true);
    }
    
    
    // if pracCount3_Flanker is active this frame...
    if (pracCount3_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount3_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount3_Flanker.tStop = t;  // not accounting for scr refresh
      pracCount3_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      pracCount3_Flanker.status = PsychoJS.Status.FINISHED;
      pracCount3_Flanker.setAutoDraw(false);
    }
    
    
    // *pracCount2_Flanker* updates
    if (t >= 1.0 && pracCount2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount2_Flanker.tStart = t;  // (not accounting for frame time here)
      pracCount2_Flanker.frameNStart = frameN;  // exact frame index
      
      pracCount2_Flanker.setAutoDraw(true);
    }
    
    
    // if pracCount2_Flanker is active this frame...
    if (pracCount2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 1.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount2_Flanker.tStop = t;  // not accounting for scr refresh
      pracCount2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      pracCount2_Flanker.status = PsychoJS.Status.FINISHED;
      pracCount2_Flanker.setAutoDraw(false);
    }
    
    
    // *pracCount1_Flanker* updates
    if (t >= 2 && pracCount1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount1_Flanker.tStart = t;  // (not accounting for frame time here)
      pracCount1_Flanker.frameNStart = frameN;  // exact frame index
      
      pracCount1_Flanker.setAutoDraw(true);
    }
    
    
    // if pracCount1_Flanker is active this frame...
    if (pracCount1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 2 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount1_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount1_Flanker.tStop = t;  // not accounting for scr refresh
      pracCount1_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      pracCount1_Flanker.status = PsychoJS.Status.FINISHED;
      pracCount1_Flanker.setAutoDraw(false);
    }
    
    
    // *pracCount_heading_Flanker* updates
    if (t >= 0.0 && pracCount_heading_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount_heading_Flanker.tStart = t;  // (not accounting for frame time here)
      pracCount_heading_Flanker.frameNStart = frameN;  // exact frame index
      
      pracCount_heading_Flanker.setAutoDraw(true);
    }
    
    
    // if pracCount_heading_Flanker is active this frame...
    if (pracCount_heading_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount_heading_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount_heading_Flanker.tStop = t;  // not accounting for scr refresh
      pracCount_heading_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      pracCount_heading_Flanker.status = PsychoJS.Status.FINISHED;
      pracCount_heading_Flanker.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_countdown_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_countdown_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_countdown_Flanker' ---
    prac_countdown_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from trialClock_Flanker
    trialClock.reset();
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (prac_countdown_FlankerMaxDurationReached) {
        prac_countdown_FlankerClock.add(prac_countdown_FlankerMaxDuration);
    } else {
        prac_countdown_FlankerClock.add(3.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_trials_FlankerMaxDurationReached;
var _prac_resp_Flanker_allKeys;
var prac_trials_FlankerMaxDuration;
var prac_trials_FlankerComponents;
function prac_trials_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_trials_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_trials_FlankerClock.reset();
    routineTimer.reset();
    prac_trials_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode3_Flanker
    if ((skipFlanker === true)) {
        practice_loop_Flanker.finished = true;
        continueRoutine = false;
    }
    
    prac_stim_Flanker.setImage(stim);
    prac_resp1_Flanker.setImage(resp1);
    prac_resp2_Flanker.setImage(resp2);
    prac_resp_Flanker.keys = undefined;
    prac_resp_Flanker.rt = undefined;
    _prac_resp_Flanker_allKeys = [];
    prac_score_value_Flanker.setText(score);
    // Run 'Begin Routine' code from time_out_code_Flanker
    time_out = 0;
    
    prac_trials_FlankerMaxDuration = prac_timeLimit
    // keep track of which components have finished
    prac_trials_FlankerComponents = [];
    prac_trials_FlankerComponents.push(prac_stim_Flanker);
    prac_trials_FlankerComponents.push(prac_resp1_Flanker);
    prac_trials_FlankerComponents.push(prac_resp2_Flanker);
    prac_trials_FlankerComponents.push(prac_resp_Flanker);
    prac_trials_FlankerComponents.push(prac_score_heading_Flanker);
    prac_trials_FlankerComponents.push(prac_score_value_Flanker);
    prac_trials_FlankerComponents.push(prac_time_remaining1_Flanker);
    
    prac_trials_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_trials_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_trials_Flanker' ---
    // get current time
    t = prac_trials_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // is it time to end the Routine? (based on local clock)
    if (t > prac_trials_FlankerMaxDuration) {
        prac_trials_FlankerMaxDurationReached = true
        continueRoutine = false
    }
    // Run 'Each Frame' code from prac_timer_Flanker
    if (trialClock.getTime() > prac_time) {
        continueRoutine = false;
        practice_loop_Flanker.finished = true;
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / prac_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *prac_stim_Flanker* updates
    if (t >= 0.0 && prac_stim_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_stim_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_stim_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_stim_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_stim_Flanker is active this frame...
    if (prac_stim_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_resp1_Flanker* updates
    if (t >= 0.0 && prac_resp1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp1_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_resp1_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_resp1_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_resp1_Flanker is active this frame...
    if (prac_resp1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_resp2_Flanker* updates
    if (t >= 0.0 && prac_resp2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_resp2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_resp2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_resp2_Flanker is active this frame...
    if (prac_resp2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_resp_Flanker* updates
    if (t >= 0.0 && prac_resp_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_resp_Flanker.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      prac_resp_Flanker.clock.reset();
      prac_resp_Flanker.start();
    }
    
    // if prac_resp_Flanker is active this frame...
    if (prac_resp_Flanker.status === PsychoJS.Status.STARTED) {
      let theseKeys = prac_resp_Flanker.getKeys({
        keyList: typeof ['q','p'] === 'string' ? [['q','p']] : ['q','p'], 
        waitRelease: false
      });
      _prac_resp_Flanker_allKeys = _prac_resp_Flanker_allKeys.concat(theseKeys);
      if (_prac_resp_Flanker_allKeys.length > 0) {
        prac_resp_Flanker.keys = _prac_resp_Flanker_allKeys[_prac_resp_Flanker_allKeys.length - 1].name;  // just the last key pressed
        prac_resp_Flanker.rt = _prac_resp_Flanker_allKeys[_prac_resp_Flanker_allKeys.length - 1].rt;
        prac_resp_Flanker.duration = _prac_resp_Flanker_allKeys[_prac_resp_Flanker_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    
    // *prac_score_heading_Flanker* updates
    if (t >= 0.0 && prac_score_heading_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_heading_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_score_heading_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_score_heading_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_score_heading_Flanker is active this frame...
    if (prac_score_heading_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_score_value_Flanker* updates
    if (t >= 0.0 && prac_score_value_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_value_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_score_value_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_score_value_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_score_value_Flanker is active this frame...
    if (prac_score_value_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_time_remaining1_Flanker* updates
    if (t >= 0 && prac_time_remaining1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      prac_time_remaining1_Flanker.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      prac_time_remaining1_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_time_remaining1_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_time_remaining1_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_time_remaining1_Flanker is active this frame...
    if (prac_time_remaining1_Flanker.status === PsychoJS.Status.STARTED) {
      // update params
      prac_time_remaining1_Flanker.setProgress(timeRemaining, false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_trials_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_trials_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_trials_Flanker' ---
    prac_trials_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    prac_resp_Flanker.stop();
    // Run 'End Routine' code from time_out_code_Flanker
    if ((! prac_resp_Flanker.keys)) {
        time_out = 1;
    } else {
        time_out = 0;
    }
    
    // the Routine "prac_trials_Flanker" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var tooSlow_FlankerMaxDurationReached;
var tooSlow_FlankerMaxDuration;
var tooSlow_FlankerComponents;
function tooSlow_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'tooSlow_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    tooSlow_FlankerClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    tooSlow_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from timeOut_score_data_Flanker
    RESP = prac_resp_Flanker.keys;
    RT = prac_resp_Flanker.rt;
    if (((trialClock.getTime() <= prac_time) && (time_out === 1))) {
        incorrect_sound.setVolume(1);
        incorrect_sound.play();
        ACC = 0;
        score -= 1;
        psychoJS.experiment.addData("RESP", RESP);
        psychoJS.experiment.addData("RT", RT);
        psychoJS.experiment.addData("Timed Out", time_out);
        psychoJS.experiment.addData("Score", score);
        psychoJS.experiment.addData("ACC", ACC);
        psychoJS.experiment.addData("PRACRIT", "Prac");
        psychoJS.experiment.addData("Task", "Flanker");
    }
    
    prac_score_value2_Flanker.setText(score);
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((time_out == 0));
    maxDurationReached = false
    tooSlow_FlankerMaxDuration = null
    // keep track of which components have finished
    tooSlow_FlankerComponents = [];
    tooSlow_FlankerComponents.push(go_faster_Flanker);
    tooSlow_FlankerComponents.push(timeOut_score_Flanker);
    tooSlow_FlankerComponents.push(prac_time_remaining2_Flanker);
    tooSlow_FlankerComponents.push(prac_score_heading2_Flanker);
    tooSlow_FlankerComponents.push(prac_score_value2_Flanker);
    
    tooSlow_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function tooSlow_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'tooSlow_Flanker' ---
    // get current time
    t = tooSlow_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *go_faster_Flanker* updates
    if (t >= 0.0 && go_faster_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      go_faster_Flanker.tStart = t;  // (not accounting for frame time here)
      go_faster_Flanker.frameNStart = frameN;  // exact frame index
      
      go_faster_Flanker.setAutoDraw(true);
    }
    
    
    // if go_faster_Flanker is active this frame...
    if (go_faster_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (go_faster_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      go_faster_Flanker.tStop = t;  // not accounting for scr refresh
      go_faster_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      go_faster_Flanker.status = PsychoJS.Status.FINISHED;
      go_faster_Flanker.setAutoDraw(false);
    }
    
    
    // *timeOut_score_Flanker* updates
    if (t >= 0.0 && timeOut_score_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      timeOut_score_Flanker.tStart = t;  // (not accounting for frame time here)
      timeOut_score_Flanker.frameNStart = frameN;  // exact frame index
      
      timeOut_score_Flanker.setAutoDraw(true);
    }
    
    
    // if timeOut_score_Flanker is active this frame...
    if (timeOut_score_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (timeOut_score_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      timeOut_score_Flanker.tStop = t;  // not accounting for scr refresh
      timeOut_score_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      timeOut_score_Flanker.status = PsychoJS.Status.FINISHED;
      timeOut_score_Flanker.setAutoDraw(false);
    }
    
    // Run 'Each Frame' code from prac_timer2_Flanker
    if (trialClock.getTime() > prac_time) {
        continueRoutine = false;
        practice_loop_Flanker.finished = true;
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / prac_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *prac_time_remaining2_Flanker* updates
    if (t >= 0 && prac_time_remaining2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      prac_time_remaining2_Flanker.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      prac_time_remaining2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_time_remaining2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_time_remaining2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_time_remaining2_Flanker is active this frame...
    if (prac_time_remaining2_Flanker.status === PsychoJS.Status.STARTED) {
      // update params
      prac_time_remaining2_Flanker.setProgress(timeRemaining, false);
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_time_remaining2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_time_remaining2_Flanker.tStop = t;  // not accounting for scr refresh
      prac_time_remaining2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_time_remaining2_Flanker.status = PsychoJS.Status.FINISHED;
      prac_time_remaining2_Flanker.setAutoDraw(false);
    }
    
    
    // *prac_score_heading2_Flanker* updates
    if (t >= 0.0 && prac_score_heading2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_heading2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_score_heading2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_score_heading2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_score_heading2_Flanker is active this frame...
    if (prac_score_heading2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_heading2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_heading2_Flanker.tStop = t;  // not accounting for scr refresh
      prac_score_heading2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_heading2_Flanker.status = PsychoJS.Status.FINISHED;
      prac_score_heading2_Flanker.setAutoDraw(false);
    }
    
    
    // *prac_score_value2_Flanker* updates
    if (t >= 0.0 && prac_score_value2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_value2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_score_value2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_score_value2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_score_value2_Flanker is active this frame...
    if (prac_score_value2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_value2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_value2_Flanker.tStop = t;  // not accounting for scr refresh
      prac_score_value2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_value2_Flanker.status = PsychoJS.Status.FINISHED;
      prac_score_value2_Flanker.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    tooSlow_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function tooSlow_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'tooSlow_Flanker' ---
    tooSlow_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    if (routineForceEnded) {
        routineTimer.reset();} else if (tooSlow_FlankerMaxDurationReached) {
        tooSlow_FlankerClock.add(tooSlow_FlankerMaxDuration);
    } else {
        tooSlow_FlankerClock.add(1.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_feedback_FlankerMaxDurationReached;
var prac_feedback_FlankerMaxDuration;
var prac_feedback_FlankerComponents;
function prac_feedback_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_feedback_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_feedback_FlankerClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    prac_feedback_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    prac_stim_feedback_Flanker.setImage(stim);
    prac_resp1_feedback_Flanker.setImage(resp1);
    prac_resp2_feedback_Flanker.setImage(resp2);
    // Run 'Begin Routine' code from prac_feedback_data_Flanker
    RESP = prac_resp_Flanker.keys;
    RT = prac_resp_Flanker.rt;
    Trial += 1;
    if (((trialClock.getTime() <= prac_time) && (time_out === 0))) {
        psychoJS.experiment.addData("RESP", RESP);
        psychoJS.experiment.addData("RT", RT);
        psychoJS.experiment.addData("Timed Out", time_out);
        if ((RESP === CRESP)) {
            ACC = 1;
            feedback_txt = "Correct!";
            score += 1;
            score_feedback = "Score +1";
            correct_sound.setVolume(1);
            correct_sound.play();
        } else {
            ACC = 0;
            feedback_txt = "Incorrect!";
            score -= 1;
            score_feedback = "Score -1";
            incorrect_sound.setVolume(1);
            incorrect_sound.play();
        }
    }
    if ((trialClock.getTime() <= prac_time)) {
        psychoJS.experiment.addData("Trial", Trial);
    }
    
    prac_feedback_text_Flanker.setText(feedback_txt);
    prac_feedback_text2_Flanker.setText(score_feedback);
    prac_feedback1_Flanker.setImage(feedback1);
    prac_feedback2_Flanker.setImage(feedback2);
    prac_score_value3_Flanker.setText(score);
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((time_out == 1));
    maxDurationReached = false
    prac_feedback_FlankerMaxDuration = null
    // keep track of which components have finished
    prac_feedback_FlankerComponents = [];
    prac_feedback_FlankerComponents.push(prac_stim_feedback_Flanker);
    prac_feedback_FlankerComponents.push(prac_resp1_feedback_Flanker);
    prac_feedback_FlankerComponents.push(prac_resp2_feedback_Flanker);
    prac_feedback_FlankerComponents.push(prac_feedback_text_Flanker);
    prac_feedback_FlankerComponents.push(prac_feedback_text2_Flanker);
    prac_feedback_FlankerComponents.push(prac_feedback1_Flanker);
    prac_feedback_FlankerComponents.push(prac_feedback2_Flanker);
    prac_feedback_FlankerComponents.push(prac_score_heading3_Flanker);
    prac_feedback_FlankerComponents.push(prac_score_value3_Flanker);
    prac_feedback_FlankerComponents.push(prac_time_remaining3_Flanker);
    
    prac_feedback_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_feedback_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_feedback_Flanker' ---
    // get current time
    t = prac_feedback_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from prac_timer3_Flanker
    if (trialClock.getTime() > prac_time) {
        continueRoutine = false;
        practice_loop_Flanker.finished = true;
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / prac_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *prac_stim_feedback_Flanker* updates
    if (t >= 0.0 && prac_stim_feedback_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_stim_feedback_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_stim_feedback_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_stim_feedback_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_stim_feedback_Flanker is active this frame...
    if (prac_stim_feedback_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_stim_feedback_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_stim_feedback_Flanker.tStop = t;  // not accounting for scr refresh
      prac_stim_feedback_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_stim_feedback_Flanker.status = PsychoJS.Status.FINISHED;
      prac_stim_feedback_Flanker.setAutoDraw(false);
    }
    
    
    // *prac_resp1_feedback_Flanker* updates
    if (t >= 0.0 && prac_resp1_feedback_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp1_feedback_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_resp1_feedback_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_resp1_feedback_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_resp1_feedback_Flanker is active this frame...
    if (prac_resp1_feedback_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_resp1_feedback_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_resp1_feedback_Flanker.tStop = t;  // not accounting for scr refresh
      prac_resp1_feedback_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_resp1_feedback_Flanker.status = PsychoJS.Status.FINISHED;
      prac_resp1_feedback_Flanker.setAutoDraw(false);
    }
    
    
    // *prac_resp2_feedback_Flanker* updates
    if (t >= 0.0 && prac_resp2_feedback_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp2_feedback_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_resp2_feedback_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_resp2_feedback_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_resp2_feedback_Flanker is active this frame...
    if (prac_resp2_feedback_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_resp2_feedback_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_resp2_feedback_Flanker.tStop = t;  // not accounting for scr refresh
      prac_resp2_feedback_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_resp2_feedback_Flanker.status = PsychoJS.Status.FINISHED;
      prac_resp2_feedback_Flanker.setAutoDraw(false);
    }
    
    
    // *prac_feedback_text_Flanker* updates
    if (t >= 0.0 && prac_feedback_text_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback_text_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_feedback_text_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_feedback_text_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_feedback_text_Flanker is active this frame...
    if (prac_feedback_text_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback_text_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback_text_Flanker.tStop = t;  // not accounting for scr refresh
      prac_feedback_text_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback_text_Flanker.status = PsychoJS.Status.FINISHED;
      prac_feedback_text_Flanker.setAutoDraw(false);
    }
    
    
    // *prac_feedback_text2_Flanker* updates
    if (t >= 0.0 && prac_feedback_text2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback_text2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_feedback_text2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_feedback_text2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_feedback_text2_Flanker is active this frame...
    if (prac_feedback_text2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback_text2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback_text2_Flanker.tStop = t;  // not accounting for scr refresh
      prac_feedback_text2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback_text2_Flanker.status = PsychoJS.Status.FINISHED;
      prac_feedback_text2_Flanker.setAutoDraw(false);
    }
    
    
    // *prac_feedback1_Flanker* updates
    if (t >= 0.0 && prac_feedback1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback1_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_feedback1_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_feedback1_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_feedback1_Flanker is active this frame...
    if (prac_feedback1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback1_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback1_Flanker.tStop = t;  // not accounting for scr refresh
      prac_feedback1_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback1_Flanker.status = PsychoJS.Status.FINISHED;
      prac_feedback1_Flanker.setAutoDraw(false);
    }
    
    
    // *prac_feedback2_Flanker* updates
    if (t >= 0.0 && prac_feedback2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_feedback2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_feedback2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_feedback2_Flanker is active this frame...
    if (prac_feedback2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback2_Flanker.tStop = t;  // not accounting for scr refresh
      prac_feedback2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback2_Flanker.status = PsychoJS.Status.FINISHED;
      prac_feedback2_Flanker.setAutoDraw(false);
    }
    
    
    // *prac_score_heading3_Flanker* updates
    if (t >= 0.0 && prac_score_heading3_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_heading3_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_score_heading3_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_score_heading3_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_score_heading3_Flanker is active this frame...
    if (prac_score_heading3_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_heading3_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_heading3_Flanker.tStop = t;  // not accounting for scr refresh
      prac_score_heading3_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_heading3_Flanker.status = PsychoJS.Status.FINISHED;
      prac_score_heading3_Flanker.setAutoDraw(false);
    }
    
    
    // *prac_score_value3_Flanker* updates
    if (t >= 0.0 && prac_score_value3_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_value3_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_score_value3_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_score_value3_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_score_value3_Flanker is active this frame...
    if (prac_score_value3_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_value3_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_value3_Flanker.tStop = t;  // not accounting for scr refresh
      prac_score_value3_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_value3_Flanker.status = PsychoJS.Status.FINISHED;
      prac_score_value3_Flanker.setAutoDraw(false);
    }
    
    
    // *prac_time_remaining3_Flanker* updates
    if (t >= 0 && prac_time_remaining3_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      prac_time_remaining3_Flanker.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      prac_time_remaining3_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_time_remaining3_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_time_remaining3_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_time_remaining3_Flanker is active this frame...
    if (prac_time_remaining3_Flanker.status === PsychoJS.Status.STARTED) {
      // update params
      prac_time_remaining3_Flanker.setProgress(timeRemaining, false);
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_time_remaining3_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_time_remaining3_Flanker.tStop = t;  // not accounting for scr refresh
      prac_time_remaining3_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      prac_time_remaining3_Flanker.status = PsychoJS.Status.FINISHED;
      prac_time_remaining3_Flanker.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_feedback_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_feedback_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_feedback_Flanker' ---
    prac_feedback_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from prac_feedback_data_Flanker
    if (((trialClock.getTime() <= prac_time) && (time_out === 0))) {
        psychoJS.experiment.addData("Score", score);
        psychoJS.experiment.addData("ACC", ACC);
        psychoJS.experiment.addData("PRACRIT", "Prac");
        psychoJS.experiment.addData("Task", "Flanker");
    }
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (prac_feedback_FlankerMaxDurationReached) {
        prac_feedback_FlankerClock.add(prac_feedback_FlankerMaxDuration);
    } else {
        prac_feedback_FlankerClock.add(1.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var pass_or_fail_FlankerMaxDurationReached;
var pass_or_fail_FlankerMaxDuration;
var pass_or_fail_FlankerComponents;
function pass_or_fail_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'pass_or_fail_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    pass_or_fail_FlankerClock.reset();
    routineTimer.reset();
    pass_or_fail_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode4_Flanker
    if ((skipFlanker === true)) {
        continueRoutine = false;
    }
    
    // Run 'Begin Routine' code from pass_fail_Flanker
    if ((score >= prac_MinScore)) {
        pass_prac = 1;
        prac_repeat_Flanker.finished = true;
    } else {
        pass_prac = 0;
    }
    
    pass_or_fail_FlankerMaxDuration = null
    // keep track of which components have finished
    pass_or_fail_FlankerComponents = [];
    
    pass_or_fail_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function pass_or_fail_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'pass_or_fail_Flanker' ---
    // get current time
    t = pass_or_fail_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    pass_or_fail_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function pass_or_fail_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'pass_or_fail_Flanker' ---
    pass_or_fail_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // the Routine "pass_or_fail_Flanker" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_failed_FlankerMaxDurationReached;
var _prac_failed_key_Flanker_allKeys;
var prac_failed_FlankerMaxDuration;
var prac_failed_FlankerComponents;
function prac_failed_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_failed_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_failed_FlankerClock.reset();
    routineTimer.reset();
    prac_failed_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode5_Flanker
    if ((skipFlanker === true)) {
        continueRoutine = false;
    }
    
    // Run 'Begin Routine' code from reset_prac_loop_Flanker
    score = 0;
    Trial = 0;
    
    prac_failed_key_Flanker.keys = undefined;
    prac_failed_key_Flanker.rt = undefined;
    _prac_failed_key_Flanker_allKeys = [];
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((pass_prac == 1));
    maxDurationReached = false
    prac_failed_FlankerMaxDuration = null
    // keep track of which components have finished
    prac_failed_FlankerComponents = [];
    prac_failed_FlankerComponents.push(prac_failed_instructions1_Flanker);
    prac_failed_FlankerComponents.push(prac_failed_instructions2_Flanker);
    prac_failed_FlankerComponents.push(prac_failed_instructions3_Flanker);
    prac_failed_FlankerComponents.push(prac_failed_instructions4_Flanker);
    prac_failed_FlankerComponents.push(prac_failed_instructions5_Flanker);
    prac_failed_FlankerComponents.push(prac_failed_instructions6_Flanker);
    prac_failed_FlankerComponents.push(prac_failed_stim1_Flanker);
    prac_failed_FlankerComponents.push(prac_failed_resp1_Flanker);
    prac_failed_FlankerComponents.push(prac_failed_resp2_Flanker);
    prac_failed_FlankerComponents.push(prac_failed_feedback1_Flanker);
    prac_failed_FlankerComponents.push(prac_failed_feedback2_Flanker);
    prac_failed_FlankerComponents.push(prac_failed_key_Flanker);
    
    prac_failed_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_failed_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_failed_Flanker' ---
    // get current time
    t = prac_failed_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *prac_failed_instructions1_Flanker* updates
    if (t >= 0.0 && prac_failed_instructions1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions1_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions1_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions1_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions1_Flanker is active this frame...
    if (prac_failed_instructions1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions2_Flanker* updates
    if (t >= 0.0 && prac_failed_instructions2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions2_Flanker is active this frame...
    if (prac_failed_instructions2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions3_Flanker* updates
    if (t >= 0.0 && prac_failed_instructions3_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions3_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions3_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions3_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions3_Flanker is active this frame...
    if (prac_failed_instructions3_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions4_Flanker* updates
    if (t >= 0.0 && prac_failed_instructions4_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions4_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions4_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions4_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions4_Flanker is active this frame...
    if (prac_failed_instructions4_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions5_Flanker* updates
    if (t >= 0.0 && prac_failed_instructions5_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions5_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions5_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions5_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions5_Flanker is active this frame...
    if (prac_failed_instructions5_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions6_Flanker* updates
    if (t >= 0.0 && prac_failed_instructions6_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions6_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions6_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions6_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions6_Flanker is active this frame...
    if (prac_failed_instructions6_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_stim1_Flanker* updates
    if (t >= 0 && prac_failed_stim1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_stim1_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_stim1_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_failed_stim1_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_failed_stim1_Flanker is active this frame...
    if (prac_failed_stim1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_resp1_Flanker* updates
    if (t >= 0.0 && prac_failed_resp1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_resp1_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_resp1_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_failed_resp1_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_failed_resp1_Flanker is active this frame...
    if (prac_failed_resp1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_resp2_Flanker* updates
    if (t >= 0.0 && prac_failed_resp2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_resp2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_resp2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_failed_resp2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_failed_resp2_Flanker is active this frame...
    if (prac_failed_resp2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_feedback1_Flanker* updates
    if (t >= 0.0 && prac_failed_feedback1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_feedback1_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_feedback1_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_failed_feedback1_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_failed_feedback1_Flanker is active this frame...
    if (prac_failed_feedback1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_feedback2_Flanker* updates
    if (t >= 0.0 && prac_failed_feedback2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_feedback2_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_feedback2_Flanker.frameNStart = frameN;  // exact frame index
      
      prac_failed_feedback2_Flanker.setAutoDraw(true);
    }
    
    
    // if prac_failed_feedback2_Flanker is active this frame...
    if (prac_failed_feedback2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_key_Flanker* updates
    if (t >= 3 && prac_failed_key_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_key_Flanker.tStart = t;  // (not accounting for frame time here)
      prac_failed_key_Flanker.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      prac_failed_key_Flanker.clock.reset();
      prac_failed_key_Flanker.start();
    }
    
    // if prac_failed_key_Flanker is active this frame...
    if (prac_failed_key_Flanker.status === PsychoJS.Status.STARTED) {
      let theseKeys = prac_failed_key_Flanker.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _prac_failed_key_Flanker_allKeys = _prac_failed_key_Flanker_allKeys.concat(theseKeys);
      if (_prac_failed_key_Flanker_allKeys.length > 0) {
        prac_failed_key_Flanker.keys = _prac_failed_key_Flanker_allKeys[_prac_failed_key_Flanker_allKeys.length - 1].name;  // just the last key pressed
        prac_failed_key_Flanker.rt = _prac_failed_key_Flanker_allKeys[_prac_failed_key_Flanker_allKeys.length - 1].rt;
        prac_failed_key_Flanker.duration = _prac_failed_key_Flanker_allKeys[_prac_failed_key_Flanker_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_failed_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_failed_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_failed_Flanker' ---
    prac_failed_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    prac_failed_key_Flanker.stop();
    // the Routine "prac_failed_Flanker" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_passed_FlankerMaxDurationReached;
var _begin_crit_Flanker_allKeys;
var prac_passed_FlankerMaxDuration;
var prac_passed_FlankerComponents;
function prac_passed_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_passed_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_passed_FlankerClock.reset();
    routineTimer.reset();
    prac_passed_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode6_Flanker
    if ((skipFlanker === true)) {
        continueRoutine = false;
    }
    
    // Run 'Begin Routine' code from reset_score_Flanker
    score = 0;
    Trial = 0;
    
    begin_crit_Flanker.keys = undefined;
    begin_crit_Flanker.rt = undefined;
    _begin_crit_Flanker_allKeys = [];
    prac_passed_FlankerMaxDuration = null
    // keep track of which components have finished
    prac_passed_FlankerComponents = [];
    prac_passed_FlankerComponents.push(crit_instructions1_Flanker);
    prac_passed_FlankerComponents.push(crit_instructions2_Flanker);
    prac_passed_FlankerComponents.push(crit_instructions3_Flanker);
    prac_passed_FlankerComponents.push(crit_instructions4_Flanker);
    prac_passed_FlankerComponents.push(crit_instructions5_Flanker);
    prac_passed_FlankerComponents.push(crit_instructions6_Flanker);
    prac_passed_FlankerComponents.push(crit_example_stim1_Flanker);
    prac_passed_FlankerComponents.push(crit_example_resp1_Flanker);
    prac_passed_FlankerComponents.push(crit_example_resp2_Flanker);
    prac_passed_FlankerComponents.push(crit_example_feedback1_Flanker);
    prac_passed_FlankerComponents.push(crit_example_feedback2_Flanker);
    prac_passed_FlankerComponents.push(begin_crit_Flanker);
    
    prac_passed_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_passed_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_passed_Flanker' ---
    // get current time
    t = prac_passed_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *crit_instructions1_Flanker* updates
    if (t >= 0.0 && crit_instructions1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions1_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_instructions1_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_instructions1_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_instructions1_Flanker is active this frame...
    if (crit_instructions1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions2_Flanker* updates
    if (t >= 0.0 && crit_instructions2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions2_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_instructions2_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_instructions2_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_instructions2_Flanker is active this frame...
    if (crit_instructions2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions3_Flanker* updates
    if (t >= 0.0 && crit_instructions3_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions3_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_instructions3_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_instructions3_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_instructions3_Flanker is active this frame...
    if (crit_instructions3_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions4_Flanker* updates
    if (t >= 0.0 && crit_instructions4_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions4_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_instructions4_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_instructions4_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_instructions4_Flanker is active this frame...
    if (crit_instructions4_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions5_Flanker* updates
    if (t >= 0.0 && crit_instructions5_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions5_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_instructions5_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_instructions5_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_instructions5_Flanker is active this frame...
    if (crit_instructions5_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions6_Flanker* updates
    if (t >= 0.0 && crit_instructions6_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions6_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_instructions6_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_instructions6_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_instructions6_Flanker is active this frame...
    if (crit_instructions6_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_stim1_Flanker* updates
    if (t >= 0 && crit_example_stim1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_stim1_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_example_stim1_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_example_stim1_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_example_stim1_Flanker is active this frame...
    if (crit_example_stim1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_resp1_Flanker* updates
    if (t >= 0.0 && crit_example_resp1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_resp1_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_example_resp1_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_example_resp1_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_example_resp1_Flanker is active this frame...
    if (crit_example_resp1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_resp2_Flanker* updates
    if (t >= 0.0 && crit_example_resp2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_resp2_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_example_resp2_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_example_resp2_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_example_resp2_Flanker is active this frame...
    if (crit_example_resp2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_feedback1_Flanker* updates
    if (t >= 0.0 && crit_example_feedback1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_feedback1_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_example_feedback1_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_example_feedback1_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_example_feedback1_Flanker is active this frame...
    if (crit_example_feedback1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_feedback2_Flanker* updates
    if (t >= 0.0 && crit_example_feedback2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_feedback2_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_example_feedback2_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_example_feedback2_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_example_feedback2_Flanker is active this frame...
    if (crit_example_feedback2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *begin_crit_Flanker* updates
    if (t >= 3 && begin_crit_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      begin_crit_Flanker.tStart = t;  // (not accounting for frame time here)
      begin_crit_Flanker.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      begin_crit_Flanker.clock.reset();
      begin_crit_Flanker.start();
    }
    
    // if begin_crit_Flanker is active this frame...
    if (begin_crit_Flanker.status === PsychoJS.Status.STARTED) {
      let theseKeys = begin_crit_Flanker.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _begin_crit_Flanker_allKeys = _begin_crit_Flanker_allKeys.concat(theseKeys);
      if (_begin_crit_Flanker_allKeys.length > 0) {
        begin_crit_Flanker.keys = _begin_crit_Flanker_allKeys[_begin_crit_Flanker_allKeys.length - 1].name;  // just the last key pressed
        begin_crit_Flanker.rt = _begin_crit_Flanker_allKeys[_begin_crit_Flanker_allKeys.length - 1].rt;
        begin_crit_Flanker.duration = _begin_crit_Flanker_allKeys[_begin_crit_Flanker_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_passed_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_passed_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_passed_Flanker' ---
    prac_passed_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // update the trial handler
    if (currentLoop instanceof MultiStairHandler) {
      currentLoop.addResponse(begin_crit_Flanker.corr, level);
    }
    psychoJS.experiment.addData('begin_crit_Flanker.keys', begin_crit_Flanker.keys);
    if (typeof begin_crit_Flanker.keys !== 'undefined') {  // we had a response
        psychoJS.experiment.addData('begin_crit_Flanker.rt', begin_crit_Flanker.rt);
        psychoJS.experiment.addData('begin_crit_Flanker.duration', begin_crit_Flanker.duration);
        routineTimer.reset();
        }
    
    begin_crit_Flanker.stop();
    // the Routine "prac_passed_Flanker" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var crit_countdown_FlankerMaxDurationReached;
var crit_countdown_FlankerMaxDuration;
var crit_countdown_FlankerComponents;
function crit_countdown_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'crit_countdown_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    crit_countdown_FlankerClock.reset(routineTimer.getTime());
    routineTimer.add(3.000000);
    crit_countdown_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode7_Flanker
    if ((skipFlanker === true)) {
        continueRoutine = false;
    }
    
    crit_countdown_FlankerMaxDuration = null
    // keep track of which components have finished
    crit_countdown_FlankerComponents = [];
    crit_countdown_FlankerComponents.push(critCount3_Flanker);
    crit_countdown_FlankerComponents.push(critCount2_Flanker);
    crit_countdown_FlankerComponents.push(critCount1_Flanker);
    crit_countdown_FlankerComponents.push(critCount_heading_Flanker);
    
    crit_countdown_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function crit_countdown_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'crit_countdown_Flanker' ---
    // get current time
    t = crit_countdown_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *critCount3_Flanker* updates
    if (t >= 0.0 && critCount3_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount3_Flanker.tStart = t;  // (not accounting for frame time here)
      critCount3_Flanker.frameNStart = frameN;  // exact frame index
      
      critCount3_Flanker.setAutoDraw(true);
    }
    
    
    // if critCount3_Flanker is active this frame...
    if (critCount3_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount3_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount3_Flanker.tStop = t;  // not accounting for scr refresh
      critCount3_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      critCount3_Flanker.status = PsychoJS.Status.FINISHED;
      critCount3_Flanker.setAutoDraw(false);
    }
    
    
    // *critCount2_Flanker* updates
    if (t >= 1.0 && critCount2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount2_Flanker.tStart = t;  // (not accounting for frame time here)
      critCount2_Flanker.frameNStart = frameN;  // exact frame index
      
      critCount2_Flanker.setAutoDraw(true);
    }
    
    
    // if critCount2_Flanker is active this frame...
    if (critCount2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 1.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount2_Flanker.tStop = t;  // not accounting for scr refresh
      critCount2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      critCount2_Flanker.status = PsychoJS.Status.FINISHED;
      critCount2_Flanker.setAutoDraw(false);
    }
    
    
    // *critCount1_Flanker* updates
    if (t >= 2 && critCount1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount1_Flanker.tStart = t;  // (not accounting for frame time here)
      critCount1_Flanker.frameNStart = frameN;  // exact frame index
      
      critCount1_Flanker.setAutoDraw(true);
    }
    
    
    // if critCount1_Flanker is active this frame...
    if (critCount1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 2 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount1_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount1_Flanker.tStop = t;  // not accounting for scr refresh
      critCount1_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      critCount1_Flanker.status = PsychoJS.Status.FINISHED;
      critCount1_Flanker.setAutoDraw(false);
    }
    
    
    // *critCount_heading_Flanker* updates
    if (t >= 0.0 && critCount_heading_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount_heading_Flanker.tStart = t;  // (not accounting for frame time here)
      critCount_heading_Flanker.frameNStart = frameN;  // exact frame index
      
      critCount_heading_Flanker.setAutoDraw(true);
    }
    
    
    // if critCount_heading_Flanker is active this frame...
    if (critCount_heading_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount_heading_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount_heading_Flanker.tStop = t;  // not accounting for scr refresh
      critCount_heading_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      critCount_heading_Flanker.status = PsychoJS.Status.FINISHED;
      critCount_heading_Flanker.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    crit_countdown_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function crit_countdown_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'crit_countdown_Flanker' ---
    crit_countdown_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from trialClock_Flanker2
    trialClock.reset();
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (crit_countdown_FlankerMaxDurationReached) {
        crit_countdown_FlankerClock.add(crit_countdown_FlankerMaxDuration);
    } else {
        crit_countdown_FlankerClock.add(3.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var crit_trials_FlankerMaxDurationReached;
var _crit_resp_Flanker_allKeys;
var crit_trials_FlankerMaxDuration;
var crit_trials_FlankerComponents;
function crit_trials_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'crit_trials_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    crit_trials_FlankerClock.reset();
    routineTimer.reset();
    crit_trials_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode8_Flanker
    if ((skipFlanker === true)) {
        critical_loop_Flanker.finished = true;
        continueRoutine = false;
    }
    
    crit_stim_image_Flanker.setImage(stim);
    crit_resp1_image_Flanker.setImage(resp1);
    crit_resp2_image_Flanker.setImage(resp2);
    crit_resp_Flanker.keys = undefined;
    crit_resp_Flanker.rt = undefined;
    _crit_resp_Flanker_allKeys = [];
    crit_score_value_Flanker.setText(score);
    crit_trials_FlankerMaxDuration = null
    // keep track of which components have finished
    crit_trials_FlankerComponents = [];
    crit_trials_FlankerComponents.push(crit_stim_image_Flanker);
    crit_trials_FlankerComponents.push(crit_resp1_image_Flanker);
    crit_trials_FlankerComponents.push(crit_resp2_image_Flanker);
    crit_trials_FlankerComponents.push(crit_resp_Flanker);
    crit_trials_FlankerComponents.push(crit_score_heading_Flanker);
    crit_trials_FlankerComponents.push(crit_score_value_Flanker);
    crit_trials_FlankerComponents.push(crit_time_remaining1_Flanker);
    
    crit_trials_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function crit_trials_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'crit_trials_Flanker' ---
    // get current time
    t = crit_trials_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from crit_timer_Flanker
    if (trialClock.getTime() > crit_time) {
        continueRoutine = false; // stops current routine
        critical_loop_Flanker.finished = true;  // ends the loop
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / crit_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *crit_stim_image_Flanker* updates
    if (t >= 0.0 && crit_stim_image_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_stim_image_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_stim_image_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_stim_image_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_stim_image_Flanker is active this frame...
    if (crit_stim_image_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_resp1_image_Flanker* updates
    if (t >= 0.0 && crit_resp1_image_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp1_image_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_resp1_image_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_resp1_image_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_resp1_image_Flanker is active this frame...
    if (crit_resp1_image_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_resp2_image_Flanker* updates
    if (t >= 0.0 && crit_resp2_image_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp2_image_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_resp2_image_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_resp2_image_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_resp2_image_Flanker is active this frame...
    if (crit_resp2_image_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_resp_Flanker* updates
    if (t >= 0.0 && crit_resp_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_resp_Flanker.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      crit_resp_Flanker.clock.reset();
      crit_resp_Flanker.start();
    }
    
    // if crit_resp_Flanker is active this frame...
    if (crit_resp_Flanker.status === PsychoJS.Status.STARTED) {
      let theseKeys = crit_resp_Flanker.getKeys({
        keyList: typeof ['q','p'] === 'string' ? [['q','p']] : ['q','p'], 
        waitRelease: false
      });
      _crit_resp_Flanker_allKeys = _crit_resp_Flanker_allKeys.concat(theseKeys);
      if (_crit_resp_Flanker_allKeys.length > 0) {
        crit_resp_Flanker.keys = _crit_resp_Flanker_allKeys[_crit_resp_Flanker_allKeys.length - 1].name;  // just the last key pressed
        crit_resp_Flanker.rt = _crit_resp_Flanker_allKeys[_crit_resp_Flanker_allKeys.length - 1].rt;
        crit_resp_Flanker.duration = _crit_resp_Flanker_allKeys[_crit_resp_Flanker_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    
    // *crit_score_heading_Flanker* updates
    if (t >= 0.0 && crit_score_heading_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_heading_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_score_heading_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_score_heading_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_score_heading_Flanker is active this frame...
    if (crit_score_heading_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_score_value_Flanker* updates
    if (t >= 0.0 && crit_score_value_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_value_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_score_value_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_score_value_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_score_value_Flanker is active this frame...
    if (crit_score_value_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_time_remaining1_Flanker* updates
    if (t >= 0 && crit_time_remaining1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      crit_time_remaining1_Flanker.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      crit_time_remaining1_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_time_remaining1_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_time_remaining1_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_time_remaining1_Flanker is active this frame...
    if (crit_time_remaining1_Flanker.status === PsychoJS.Status.STARTED) {
      // update params
      crit_time_remaining1_Flanker.setProgress(timeRemaining, false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    crit_trials_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function crit_trials_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'crit_trials_Flanker' ---
    crit_trials_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    crit_resp_Flanker.stop();
    // the Routine "crit_trials_Flanker" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var crit_feedback_FlankerMaxDurationReached;
var crit_feedback_FlankerMaxDuration;
var crit_feedback_FlankerComponents;
function crit_feedback_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'crit_feedback_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    crit_feedback_FlankerClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    crit_feedback_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    crit_stim_feedback_Flanker.setImage(stim);
    crit_resp1_feedback_Flanker.setImage(resp1);
    crit_resp2_feedback_Flanker.setImage(resp2);
    // Run 'Begin Routine' code from crit_feedback_data_Flanker
    RESP = crit_resp_Flanker.keys;
    RT = crit_resp_Flanker.rt;
    Trial += 1;
    if ((trialClock.getTime() <= crit_time)) {
        if ((RESP === CRESP)) {
            ACC = 1;
            feedback_txt = "Correct!";
            score += 1;
            score_feedback = "Score +1";
            correct_sound.setVolume(1);
            correct_sound.play();
        } else {
            ACC = 0;
            feedback_txt = "Incorrect!";
            score -= 1;
            score_feedback = "Score -1";
            incorrect_sound.setVolume(1);
            incorrect_sound.play();
        }
    }
    if ((trialClock.getTime() <= crit_time)) {
        psychoJS.experiment.addData("Trial", Trial);
        psychoJS.experiment.addData("RESP", RESP);
        psychoJS.experiment.addData("RT", RT);
        psychoJS.experiment.addData("Score", score);
        psychoJS.experiment.addData("ACC", ACC);
        psychoJS.experiment.addData("PRACRIT", "Crit");
        psychoJS.experiment.addData("Task", "Flanker");
    }
    
    crit_feedback_text1_Flanker.setText(feedback_txt);
    crit_feedback_text2_Flanker.setText(score_feedback);
    crit_feedback1_Flanker.setImage(feedback1);
    crit_feedback2_Flanker.setImage(feedback2);
    crit_score_value2_Flanker.setText(score);
    crit_feedback_FlankerMaxDuration = null
    // keep track of which components have finished
    crit_feedback_FlankerComponents = [];
    crit_feedback_FlankerComponents.push(crit_stim_feedback_Flanker);
    crit_feedback_FlankerComponents.push(crit_resp1_feedback_Flanker);
    crit_feedback_FlankerComponents.push(crit_resp2_feedback_Flanker);
    crit_feedback_FlankerComponents.push(crit_feedback_text1_Flanker);
    crit_feedback_FlankerComponents.push(crit_feedback_text2_Flanker);
    crit_feedback_FlankerComponents.push(crit_feedback1_Flanker);
    crit_feedback_FlankerComponents.push(crit_feedback2_Flanker);
    crit_feedback_FlankerComponents.push(crit_score_heading2_Flanker);
    crit_feedback_FlankerComponents.push(crit_score_value2_Flanker);
    crit_feedback_FlankerComponents.push(crit_time_remaining2_Flanker);
    
    crit_feedback_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function crit_feedback_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'crit_feedback_Flanker' ---
    // get current time
    t = crit_feedback_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from crit_timer2_Flanker
    if (trialClock.getTime() > crit_time) {
        continueRoutine = false; // stops current routine
        critical_loop_Flanker.finished = true;  // ends the loop
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / crit_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *crit_stim_feedback_Flanker* updates
    if (t >= 0.0 && crit_stim_feedback_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_stim_feedback_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_stim_feedback_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_stim_feedback_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_stim_feedback_Flanker is active this frame...
    if (crit_stim_feedback_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_stim_feedback_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_stim_feedback_Flanker.tStop = t;  // not accounting for scr refresh
      crit_stim_feedback_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      crit_stim_feedback_Flanker.status = PsychoJS.Status.FINISHED;
      crit_stim_feedback_Flanker.setAutoDraw(false);
    }
    
    
    // *crit_resp1_feedback_Flanker* updates
    if (t >= 0.0 && crit_resp1_feedback_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp1_feedback_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_resp1_feedback_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_resp1_feedback_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_resp1_feedback_Flanker is active this frame...
    if (crit_resp1_feedback_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_resp1_feedback_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_resp1_feedback_Flanker.tStop = t;  // not accounting for scr refresh
      crit_resp1_feedback_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      crit_resp1_feedback_Flanker.status = PsychoJS.Status.FINISHED;
      crit_resp1_feedback_Flanker.setAutoDraw(false);
    }
    
    
    // *crit_resp2_feedback_Flanker* updates
    if (t >= 0.0 && crit_resp2_feedback_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp2_feedback_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_resp2_feedback_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_resp2_feedback_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_resp2_feedback_Flanker is active this frame...
    if (crit_resp2_feedback_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_resp2_feedback_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_resp2_feedback_Flanker.tStop = t;  // not accounting for scr refresh
      crit_resp2_feedback_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      crit_resp2_feedback_Flanker.status = PsychoJS.Status.FINISHED;
      crit_resp2_feedback_Flanker.setAutoDraw(false);
    }
    
    
    // *crit_feedback_text1_Flanker* updates
    if (t >= 0.0 && crit_feedback_text1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback_text1_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_feedback_text1_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_feedback_text1_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_feedback_text1_Flanker is active this frame...
    if (crit_feedback_text1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback_text1_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback_text1_Flanker.tStop = t;  // not accounting for scr refresh
      crit_feedback_text1_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback_text1_Flanker.status = PsychoJS.Status.FINISHED;
      crit_feedback_text1_Flanker.setAutoDraw(false);
    }
    
    
    // *crit_feedback_text2_Flanker* updates
    if (t >= 0.0 && crit_feedback_text2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback_text2_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_feedback_text2_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_feedback_text2_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_feedback_text2_Flanker is active this frame...
    if (crit_feedback_text2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback_text2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback_text2_Flanker.tStop = t;  // not accounting for scr refresh
      crit_feedback_text2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback_text2_Flanker.status = PsychoJS.Status.FINISHED;
      crit_feedback_text2_Flanker.setAutoDraw(false);
    }
    
    
    // *crit_feedback1_Flanker* updates
    if (t >= 0.0 && crit_feedback1_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback1_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_feedback1_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_feedback1_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_feedback1_Flanker is active this frame...
    if (crit_feedback1_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback1_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback1_Flanker.tStop = t;  // not accounting for scr refresh
      crit_feedback1_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback1_Flanker.status = PsychoJS.Status.FINISHED;
      crit_feedback1_Flanker.setAutoDraw(false);
    }
    
    
    // *crit_feedback2_Flanker* updates
    if (t >= 0.0 && crit_feedback2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback2_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_feedback2_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_feedback2_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_feedback2_Flanker is active this frame...
    if (crit_feedback2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback2_Flanker.tStop = t;  // not accounting for scr refresh
      crit_feedback2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback2_Flanker.status = PsychoJS.Status.FINISHED;
      crit_feedback2_Flanker.setAutoDraw(false);
    }
    
    
    // *crit_score_heading2_Flanker* updates
    if (t >= 0.0 && crit_score_heading2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_heading2_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_score_heading2_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_score_heading2_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_score_heading2_Flanker is active this frame...
    if (crit_score_heading2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_score_heading2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_score_heading2_Flanker.tStop = t;  // not accounting for scr refresh
      crit_score_heading2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      crit_score_heading2_Flanker.status = PsychoJS.Status.FINISHED;
      crit_score_heading2_Flanker.setAutoDraw(false);
    }
    
    
    // *crit_score_value2_Flanker* updates
    if (t >= 0.0 && crit_score_value2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_value2_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_score_value2_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_score_value2_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_score_value2_Flanker is active this frame...
    if (crit_score_value2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_score_value2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_score_value2_Flanker.tStop = t;  // not accounting for scr refresh
      crit_score_value2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      crit_score_value2_Flanker.status = PsychoJS.Status.FINISHED;
      crit_score_value2_Flanker.setAutoDraw(false);
    }
    
    
    // *crit_time_remaining2_Flanker* updates
    if (t >= 0 && crit_time_remaining2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      crit_time_remaining2_Flanker.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      crit_time_remaining2_Flanker.tStart = t;  // (not accounting for frame time here)
      crit_time_remaining2_Flanker.frameNStart = frameN;  // exact frame index
      
      crit_time_remaining2_Flanker.setAutoDraw(true);
    }
    
    
    // if crit_time_remaining2_Flanker is active this frame...
    if (crit_time_remaining2_Flanker.status === PsychoJS.Status.STARTED) {
      // update params
      crit_time_remaining2_Flanker.setProgress(timeRemaining, false);
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_time_remaining2_Flanker.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_time_remaining2_Flanker.tStop = t;  // not accounting for scr refresh
      crit_time_remaining2_Flanker.frameNStop = frameN;  // exact frame index
      // update status
      crit_time_remaining2_Flanker.status = PsychoJS.Status.FINISHED;
      crit_time_remaining2_Flanker.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    crit_feedback_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function crit_feedback_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'crit_feedback_Flanker' ---
    crit_feedback_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from crit_feedback_data_Flanker
    if ((trialClock.getTime() <= crit_time)) {
        if (ACC) {
            if ((trial_type === "Fully_Congruent")) {
                Fully_Congruent_Correct += 1;
            }
            if ((trial_type === "Fully_Incongruent")) {
                Fully_Incongruent_Correct += 1;
            }
            if ((trial_type === "StimCongruent_RespIncongruent")) {
                StimCongruent_RespIncongruent_Correct += 1;
            }
            if ((trial_type === "StimIncongruent_RespCongruent")) {
                StimIncongruent_RespCongruent_Correct += 1;
            }
        } else {
            if ((! ACC)) {
                if ((trial_type === "Fully_Congruent")) {
                    Fully_Congruent_Incorrect += 1;
                }
                if ((trial_type === "Fully_Incongruent")) {
                    Fully_Incongruent_Incorrect += 1;
                }
                if ((trial_type === "StimCongruent_RespIncongruent")) {
                    StimCongruent_RespIncongruent_Incorrect += 1;
                }
                if ((trial_type === "StimIncongruent_RespCongruent")) {
                    StimIncongruent_RespCongruent_Incorrect += 1;
                }
            }
        }
    }
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (crit_feedback_FlankerMaxDurationReached) {
        crit_feedback_FlankerClock.add(crit_feedback_FlankerMaxDuration);
    } else {
        crit_feedback_FlankerClock.add(1.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var finished_FlankerMaxDurationReached;
var _begin_Simon_allKeys;
var finished_FlankerMaxDuration;
var finished_FlankerComponents;
function finished_FlankerRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'finished_Flanker' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    finished_FlankerClock.reset();
    routineTimer.reset();
    finished_FlankerMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from skipCode9_Flanker
    if ((skipFlanker === true)) {
        continueRoutine = false;
    }
    
    final_score_vlaue_Flanker.setText(score);
    // Run 'Begin Routine' code from save_final_data_Flanker
    psychoJS.experiment.addData("Fully Congruent Correct", Fully_Congruent_Correct);
    psychoJS.experiment.addData("Fully Congruent Incorrect", Fully_Congruent_Incorrect);
    psychoJS.experiment.addData("Fully Incongruent Correct", Fully_Incongruent_Correct);
    psychoJS.experiment.addData("Fully Incongruent Incorrect", Fully_Incongruent_Incorrect);
    psychoJS.experiment.addData("StimCongruent RespIncongruent Correct", StimCongruent_RespIncongruent_Correct);
    psychoJS.experiment.addData("StimCongruent RespIncongruent Incorrect", StimCongruent_RespIncongruent_Incorrect);
    psychoJS.experiment.addData("StimIncongruent RespCongruent Correct", StimIncongruent_RespCongruent_Correct);
    psychoJS.experiment.addData("StimIncongruent RespCongruent Incorrect", StimIncongruent_RespCongruent_Incorrect);
    total_correct = (((Fully_Congruent_Correct + Fully_Incongruent_Correct) + StimCongruent_RespIncongruent_Correct) + StimIncongruent_RespCongruent_Correct);
    total_incorrect = (((Fully_Congruent_Incorrect + Fully_Incongruent_Incorrect) + StimCongruent_RespIncongruent_Incorrect) + StimIncongruent_RespCongruent_Incorrect);
    psychoJS.experiment.addData("Total Correct", total_correct);
    psychoJS.experiment.addData("Total Incorrect", total_incorrect);
    psychoJS.experiment.addData("Final Score", score);
    psychoJS.experiment.addData("PracRepeats", PracRepeats);
    CompletionTime = (runningClock.getTime() / 60);
    psychoJS.experiment.addData("Completion Time", CompletionTime);
    psychoJS.experiment.addData("Task", "Flanker");
    
    begin_Simon.keys = undefined;
    begin_Simon.rt = undefined;
    _begin_Simon_allKeys = [];
    finished_FlankerMaxDuration = null
    // keep track of which components have finished
    finished_FlankerComponents = [];
    finished_FlankerComponents.push(finished_text_Flanker);
    finished_FlankerComponents.push(finished_text2_Flanker);
    finished_FlankerComponents.push(final_score_Flanker);
    finished_FlankerComponents.push(final_score_vlaue_Flanker);
    finished_FlankerComponents.push(begin_Simon);
    
    finished_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function finished_FlankerRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'finished_Flanker' ---
    // get current time
    t = finished_FlankerClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *finished_text_Flanker* updates
    if (t >= 0.0 && finished_text_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      finished_text_Flanker.tStart = t;  // (not accounting for frame time here)
      finished_text_Flanker.frameNStart = frameN;  // exact frame index
      
      finished_text_Flanker.setAutoDraw(true);
    }
    
    
    // if finished_text_Flanker is active this frame...
    if (finished_text_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *finished_text2_Flanker* updates
    if (t >= 0.0 && finished_text2_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      finished_text2_Flanker.tStart = t;  // (not accounting for frame time here)
      finished_text2_Flanker.frameNStart = frameN;  // exact frame index
      
      finished_text2_Flanker.setAutoDraw(true);
    }
    
    
    // if finished_text2_Flanker is active this frame...
    if (finished_text2_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *final_score_Flanker* updates
    if (t >= 0.0 && final_score_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      final_score_Flanker.tStart = t;  // (not accounting for frame time here)
      final_score_Flanker.frameNStart = frameN;  // exact frame index
      
      final_score_Flanker.setAutoDraw(true);
    }
    
    
    // if final_score_Flanker is active this frame...
    if (final_score_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *final_score_vlaue_Flanker* updates
    if (t >= 0.0 && final_score_vlaue_Flanker.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      final_score_vlaue_Flanker.tStart = t;  // (not accounting for frame time here)
      final_score_vlaue_Flanker.frameNStart = frameN;  // exact frame index
      
      final_score_vlaue_Flanker.setAutoDraw(true);
    }
    
    
    // if final_score_vlaue_Flanker is active this frame...
    if (final_score_vlaue_Flanker.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *begin_Simon* updates
    if (t >= 0.5 && begin_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      begin_Simon.tStart = t;  // (not accounting for frame time here)
      begin_Simon.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      begin_Simon.clock.reset();
      begin_Simon.start();
    }
    
    // if begin_Simon is active this frame...
    if (begin_Simon.status === PsychoJS.Status.STARTED) {
      let theseKeys = begin_Simon.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _begin_Simon_allKeys = _begin_Simon_allKeys.concat(theseKeys);
      if (_begin_Simon_allKeys.length > 0) {
        begin_Simon.keys = _begin_Simon_allKeys[_begin_Simon_allKeys.length - 1].name;  // just the last key pressed
        begin_Simon.rt = _begin_Simon_allKeys[_begin_Simon_allKeys.length - 1].rt;
        begin_Simon.duration = _begin_Simon_allKeys[_begin_Simon_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    finished_FlankerComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function finished_FlankerRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'finished_Flanker' ---
    finished_FlankerComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from save_final_data_Flanker
    Trial = 0;
    ACC = 0;
    score = 0;
    pass_prac = 0;
    time_out = 0;
    Fully_Congruent_Correct = 0;
    Fully_Incongruent_Correct = 0;
    StimCongruent_RespIncongruent_Correct = 0;
    StimIncongruent_RespCongruent_Correct = 0;
    Fully_Congruent_Incorrect = 0;
    Fully_Incongruent_Incorrect = 0;
    StimCongruent_RespIncongruent_Incorrect = 0;
    StimIncongruent_RespCongruent_Incorrect = 0;
    PracRepeats = 0;
    
    begin_Simon.stop();
    // the Routine "finished_Flanker" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_instructions_SimonMaxDurationReached;
var _begin_prac_Simon_allKeys;
var prac_instructions_SimonMaxDuration;
var prac_instructions_SimonComponents;
function prac_instructions_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_instructions_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_instructions_SimonClock.reset();
    routineTimer.reset();
    prac_instructions_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    begin_prac_Simon.keys = undefined;
    begin_prac_Simon.rt = undefined;
    _begin_prac_Simon_allKeys = [];
    // Run 'Begin Routine' code from runningClock_Simon
    runningClock.reset();
    
    prac_instructions_SimonMaxDuration = null
    // keep track of which components have finished
    prac_instructions_SimonComponents = [];
    prac_instructions_SimonComponents.push(prac_instructions1_Simon);
    prac_instructions_SimonComponents.push(prac_instructions2_Simon);
    prac_instructions_SimonComponents.push(prac_instructions3_Simon);
    prac_instructions_SimonComponents.push(prac_instructions4_Simon);
    prac_instructions_SimonComponents.push(prac_example_stim1_Simon);
    prac_instructions_SimonComponents.push(prac_example_stim2_Simon);
    prac_instructions_SimonComponents.push(prac_example_resp1_Simon);
    prac_instructions_SimonComponents.push(prac_example_resp2_Simon);
    prac_instructions_SimonComponents.push(prac_example_feedback1_Simon);
    prac_instructions_SimonComponents.push(prac_example_feedback2_Simon);
    prac_instructions_SimonComponents.push(begin_prac_Simon);
    
    prac_instructions_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_instructions_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_instructions_Simon' ---
    // get current time
    t = prac_instructions_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *prac_instructions1_Simon* updates
    if (t >= 0.0 && prac_instructions1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_instructions1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_instructions1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_instructions1_Simon is active this frame...
    if (prac_instructions1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions2_Simon* updates
    if (t >= 0.0 && prac_instructions2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_instructions2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_instructions2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_instructions2_Simon is active this frame...
    if (prac_instructions2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions3_Simon* updates
    if (t >= 0.0 && prac_instructions3_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions3_Simon.tStart = t;  // (not accounting for frame time here)
      prac_instructions3_Simon.frameNStart = frameN;  // exact frame index
      
      prac_instructions3_Simon.setAutoDraw(true);
    }
    
    
    // if prac_instructions3_Simon is active this frame...
    if (prac_instructions3_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_instructions4_Simon* updates
    if (t >= 0.0 && prac_instructions4_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_instructions4_Simon.tStart = t;  // (not accounting for frame time here)
      prac_instructions4_Simon.frameNStart = frameN;  // exact frame index
      
      prac_instructions4_Simon.setAutoDraw(true);
    }
    
    
    // if prac_instructions4_Simon is active this frame...
    if (prac_instructions4_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_stim1_Simon* updates
    if (t >= 0 && prac_example_stim1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_stim1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_example_stim1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_example_stim1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_example_stim1_Simon is active this frame...
    if (prac_example_stim1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_stim2_Simon* updates
    if (t >= 0 && prac_example_stim2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_stim2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_example_stim2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_example_stim2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_example_stim2_Simon is active this frame...
    if (prac_example_stim2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_resp1_Simon* updates
    if (t >= 0.0 && prac_example_resp1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_resp1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_example_resp1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_example_resp1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_example_resp1_Simon is active this frame...
    if (prac_example_resp1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_resp2_Simon* updates
    if (t >= 0.0 && prac_example_resp2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_resp2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_example_resp2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_example_resp2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_example_resp2_Simon is active this frame...
    if (prac_example_resp2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_feedback1_Simon* updates
    if (t >= 0.0 && prac_example_feedback1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_feedback1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_example_feedback1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_example_feedback1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_example_feedback1_Simon is active this frame...
    if (prac_example_feedback1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_example_feedback2_Simon* updates
    if (t >= 0.0 && prac_example_feedback2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_example_feedback2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_example_feedback2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_example_feedback2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_example_feedback2_Simon is active this frame...
    if (prac_example_feedback2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *begin_prac_Simon* updates
    if (t >= 3 && begin_prac_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      begin_prac_Simon.tStart = t;  // (not accounting for frame time here)
      begin_prac_Simon.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      begin_prac_Simon.clock.reset();
      begin_prac_Simon.start();
    }
    
    // if begin_prac_Simon is active this frame...
    if (begin_prac_Simon.status === PsychoJS.Status.STARTED) {
      let theseKeys = begin_prac_Simon.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _begin_prac_Simon_allKeys = _begin_prac_Simon_allKeys.concat(theseKeys);
      if (_begin_prac_Simon_allKeys.length > 0) {
        begin_prac_Simon.keys = _begin_prac_Simon_allKeys[_begin_prac_Simon_allKeys.length - 1].name;  // just the last key pressed
        begin_prac_Simon.rt = _begin_prac_Simon_allKeys[_begin_prac_Simon_allKeys.length - 1].rt;
        begin_prac_Simon.duration = _begin_prac_Simon_allKeys[_begin_prac_Simon_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_instructions_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_instructions_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_instructions_Simon' ---
    prac_instructions_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // update the trial handler
    if (currentLoop instanceof MultiStairHandler) {
      currentLoop.addResponse(begin_prac_Simon.corr, level);
    }
    psychoJS.experiment.addData('begin_prac_Simon.keys', begin_prac_Simon.keys);
    if (typeof begin_prac_Simon.keys !== 'undefined') {  // we had a response
        psychoJS.experiment.addData('begin_prac_Simon.rt', begin_prac_Simon.rt);
        psychoJS.experiment.addData('begin_prac_Simon.duration', begin_prac_Simon.duration);
        routineTimer.reset();
        }
    
    begin_prac_Simon.stop();
    // the Routine "prac_instructions_Simon" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_countdown_SimonMaxDurationReached;
var prac_countdown_SimonMaxDuration;
var prac_countdown_SimonComponents;
function prac_countdown_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_countdown_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_countdown_SimonClock.reset(routineTimer.getTime());
    routineTimer.add(3.000000);
    prac_countdown_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from TrackPracReps_Simon
    PracRepeats += 1;
    
    prac_countdown_SimonMaxDuration = null
    // keep track of which components have finished
    prac_countdown_SimonComponents = [];
    prac_countdown_SimonComponents.push(pracCount3_Simon);
    prac_countdown_SimonComponents.push(pracCount2_Simon);
    prac_countdown_SimonComponents.push(pracCount1_Simon);
    prac_countdown_SimonComponents.push(pracCount_heading_Simon);
    
    prac_countdown_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_countdown_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_countdown_Simon' ---
    // get current time
    t = prac_countdown_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *pracCount3_Simon* updates
    if (t >= 0.0 && pracCount3_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount3_Simon.tStart = t;  // (not accounting for frame time here)
      pracCount3_Simon.frameNStart = frameN;  // exact frame index
      
      pracCount3_Simon.setAutoDraw(true);
    }
    
    
    // if pracCount3_Simon is active this frame...
    if (pracCount3_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount3_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount3_Simon.tStop = t;  // not accounting for scr refresh
      pracCount3_Simon.frameNStop = frameN;  // exact frame index
      // update status
      pracCount3_Simon.status = PsychoJS.Status.FINISHED;
      pracCount3_Simon.setAutoDraw(false);
    }
    
    
    // *pracCount2_Simon* updates
    if (t >= 1.0 && pracCount2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount2_Simon.tStart = t;  // (not accounting for frame time here)
      pracCount2_Simon.frameNStart = frameN;  // exact frame index
      
      pracCount2_Simon.setAutoDraw(true);
    }
    
    
    // if pracCount2_Simon is active this frame...
    if (pracCount2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 1.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount2_Simon.tStop = t;  // not accounting for scr refresh
      pracCount2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      pracCount2_Simon.status = PsychoJS.Status.FINISHED;
      pracCount2_Simon.setAutoDraw(false);
    }
    
    
    // *pracCount1_Simon* updates
    if (t >= 2 && pracCount1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount1_Simon.tStart = t;  // (not accounting for frame time here)
      pracCount1_Simon.frameNStart = frameN;  // exact frame index
      
      pracCount1_Simon.setAutoDraw(true);
    }
    
    
    // if pracCount1_Simon is active this frame...
    if (pracCount1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 2 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount1_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount1_Simon.tStop = t;  // not accounting for scr refresh
      pracCount1_Simon.frameNStop = frameN;  // exact frame index
      // update status
      pracCount1_Simon.status = PsychoJS.Status.FINISHED;
      pracCount1_Simon.setAutoDraw(false);
    }
    
    
    // *pracCount_heading_Simon* updates
    if (t >= 0.0 && pracCount_heading_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      pracCount_heading_Simon.tStart = t;  // (not accounting for frame time here)
      pracCount_heading_Simon.frameNStart = frameN;  // exact frame index
      
      pracCount_heading_Simon.setAutoDraw(true);
    }
    
    
    // if pracCount_heading_Simon is active this frame...
    if (pracCount_heading_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (pracCount_heading_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      pracCount_heading_Simon.tStop = t;  // not accounting for scr refresh
      pracCount_heading_Simon.frameNStop = frameN;  // exact frame index
      // update status
      pracCount_heading_Simon.status = PsychoJS.Status.FINISHED;
      pracCount_heading_Simon.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_countdown_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_countdown_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_countdown_Simon' ---
    prac_countdown_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from trialClock_Simon
    trialClock.reset();
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (prac_countdown_SimonMaxDurationReached) {
        prac_countdown_SimonClock.add(prac_countdown_SimonMaxDuration);
    } else {
        prac_countdown_SimonClock.add(3.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_trials_SimonMaxDurationReached;
var _prac_resp_Simon_allKeys;
var prac_trials_SimonMaxDuration;
var prac_trials_SimonComponents;
function prac_trials_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_trials_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_trials_SimonClock.reset();
    routineTimer.reset();
    prac_trials_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    prac_stim1_Simon.setImage(stim);
    prac_stim2_Simon.setImage(stim2);
    prac_resp1_Simon.setImage(resp1);
    prac_resp2_Simon.setImage(resp2);
    prac_resp_Simon.keys = undefined;
    prac_resp_Simon.rt = undefined;
    _prac_resp_Simon_allKeys = [];
    prac_score_value_Simon.setText(score);
    // Run 'Begin Routine' code from time_out_code_Simon
    time_out = 0;
    
    prac_trials_SimonMaxDuration = prac_timeLimit
    // keep track of which components have finished
    prac_trials_SimonComponents = [];
    prac_trials_SimonComponents.push(prac_stim1_Simon);
    prac_trials_SimonComponents.push(prac_stim2_Simon);
    prac_trials_SimonComponents.push(prac_resp1_Simon);
    prac_trials_SimonComponents.push(prac_resp2_Simon);
    prac_trials_SimonComponents.push(prac_resp_Simon);
    prac_trials_SimonComponents.push(prac_score_heading_Simon);
    prac_trials_SimonComponents.push(prac_score_value_Simon);
    prac_trials_SimonComponents.push(prac_time_remaining1_Simon);
    
    prac_trials_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_trials_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_trials_Simon' ---
    // get current time
    t = prac_trials_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // is it time to end the Routine? (based on local clock)
    if (t > prac_trials_SimonMaxDuration) {
        prac_trials_SimonMaxDurationReached = true
        continueRoutine = false
    }
    // Run 'Each Frame' code from prac_timer_Simon
    if (trialClock.getTime() > prac_time) {
        continueRoutine = false;
        practice_loop_Simon.finished = true;
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / prac_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *prac_stim1_Simon* updates
    if (t >= 0 && prac_stim1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_stim1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_stim1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_stim1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_stim1_Simon is active this frame...
    if (prac_stim1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_stim2_Simon* updates
    if (t >= 0 && prac_stim2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_stim2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_stim2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_stim2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_stim2_Simon is active this frame...
    if (prac_stim2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_resp1_Simon* updates
    if (t >= 0.0 && prac_resp1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_resp1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_resp1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_resp1_Simon is active this frame...
    if (prac_resp1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_resp2_Simon* updates
    if (t >= 0.0 && prac_resp2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_resp2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_resp2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_resp2_Simon is active this frame...
    if (prac_resp2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_resp_Simon* updates
    if (t >= 0.0 && prac_resp_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp_Simon.tStart = t;  // (not accounting for frame time here)
      prac_resp_Simon.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      prac_resp_Simon.clock.reset();
      prac_resp_Simon.start();
    }
    
    // if prac_resp_Simon is active this frame...
    if (prac_resp_Simon.status === PsychoJS.Status.STARTED) {
      let theseKeys = prac_resp_Simon.getKeys({
        keyList: typeof ['q','p'] === 'string' ? [['q','p']] : ['q','p'], 
        waitRelease: false
      });
      _prac_resp_Simon_allKeys = _prac_resp_Simon_allKeys.concat(theseKeys);
      if (_prac_resp_Simon_allKeys.length > 0) {
        prac_resp_Simon.keys = _prac_resp_Simon_allKeys[_prac_resp_Simon_allKeys.length - 1].name;  // just the last key pressed
        prac_resp_Simon.rt = _prac_resp_Simon_allKeys[_prac_resp_Simon_allKeys.length - 1].rt;
        prac_resp_Simon.duration = _prac_resp_Simon_allKeys[_prac_resp_Simon_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    
    // *prac_score_heading_Simon* updates
    if (t >= 0.0 && prac_score_heading_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_heading_Simon.tStart = t;  // (not accounting for frame time here)
      prac_score_heading_Simon.frameNStart = frameN;  // exact frame index
      
      prac_score_heading_Simon.setAutoDraw(true);
    }
    
    
    // if prac_score_heading_Simon is active this frame...
    if (prac_score_heading_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_score_value_Simon* updates
    if (t >= 0.0 && prac_score_value_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_value_Simon.tStart = t;  // (not accounting for frame time here)
      prac_score_value_Simon.frameNStart = frameN;  // exact frame index
      
      prac_score_value_Simon.setAutoDraw(true);
    }
    
    
    // if prac_score_value_Simon is active this frame...
    if (prac_score_value_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_time_remaining1_Simon* updates
    if (t >= 0 && prac_time_remaining1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      prac_time_remaining1_Simon.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      prac_time_remaining1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_time_remaining1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_time_remaining1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_time_remaining1_Simon is active this frame...
    if (prac_time_remaining1_Simon.status === PsychoJS.Status.STARTED) {
      // update params
      prac_time_remaining1_Simon.setProgress(timeRemaining, false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_trials_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_trials_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_trials_Simon' ---
    prac_trials_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    prac_resp_Simon.stop();
    // Run 'End Routine' code from time_out_code_Simon
    if ((! prac_resp_Simon.keys)) {
        time_out = 1;
    } else {
        time_out = 0;
    }
    
    // the Routine "prac_trials_Simon" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var tooSlow_SimonMaxDurationReached;
var tooSlow_SimonMaxDuration;
var tooSlow_SimonComponents;
function tooSlow_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'tooSlow_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    tooSlow_SimonClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    tooSlow_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from timeOut_score_data_Simon
    RESP = prac_resp_Simon.keys;
    RT = prac_resp_Simon.rt;
    if (((trialClock.getTime() <= prac_time) && (time_out === 1))) {
        incorrect_sound.setVolume(1);
        incorrect_sound.play();
        ACC = 0;
        score -= 1;
        psychoJS.experiment.addData("RESP", RESP);
        psychoJS.experiment.addData("RT", RT);
        psychoJS.experiment.addData("Timed Out", time_out);
        psychoJS.experiment.addData("Score", score);
        psychoJS.experiment.addData("ACC", ACC);
        psychoJS.experiment.addData("PRACRIT", "Prac");
        psychoJS.experiment.addData("Task", "Simon");
    }
    
    prac_score_value2_Simon.setText(score);
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((time_out == 0));
    maxDurationReached = false
    tooSlow_SimonMaxDuration = null
    // keep track of which components have finished
    tooSlow_SimonComponents = [];
    tooSlow_SimonComponents.push(go_faster_Simon);
    tooSlow_SimonComponents.push(timeOut_score_Simon);
    tooSlow_SimonComponents.push(prac_time_remaining2_Simon);
    tooSlow_SimonComponents.push(prac_score_heading2_Simon);
    tooSlow_SimonComponents.push(prac_score_value2_Simon);
    
    tooSlow_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function tooSlow_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'tooSlow_Simon' ---
    // get current time
    t = tooSlow_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *go_faster_Simon* updates
    if (t >= 0.0 && go_faster_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      go_faster_Simon.tStart = t;  // (not accounting for frame time here)
      go_faster_Simon.frameNStart = frameN;  // exact frame index
      
      go_faster_Simon.setAutoDraw(true);
    }
    
    
    // if go_faster_Simon is active this frame...
    if (go_faster_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (go_faster_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      go_faster_Simon.tStop = t;  // not accounting for scr refresh
      go_faster_Simon.frameNStop = frameN;  // exact frame index
      // update status
      go_faster_Simon.status = PsychoJS.Status.FINISHED;
      go_faster_Simon.setAutoDraw(false);
    }
    
    
    // *timeOut_score_Simon* updates
    if (t >= 0.0 && timeOut_score_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      timeOut_score_Simon.tStart = t;  // (not accounting for frame time here)
      timeOut_score_Simon.frameNStart = frameN;  // exact frame index
      
      timeOut_score_Simon.setAutoDraw(true);
    }
    
    
    // if timeOut_score_Simon is active this frame...
    if (timeOut_score_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (timeOut_score_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      timeOut_score_Simon.tStop = t;  // not accounting for scr refresh
      timeOut_score_Simon.frameNStop = frameN;  // exact frame index
      // update status
      timeOut_score_Simon.status = PsychoJS.Status.FINISHED;
      timeOut_score_Simon.setAutoDraw(false);
    }
    
    // Run 'Each Frame' code from prac_timer2_Simon
    if (trialClock.getTime() > prac_time) {
        continueRoutine = false;
        practice_loop_Simon.finished = true;
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / prac_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *prac_time_remaining2_Simon* updates
    if (t >= 0 && prac_time_remaining2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      prac_time_remaining2_Simon.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      prac_time_remaining2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_time_remaining2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_time_remaining2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_time_remaining2_Simon is active this frame...
    if (prac_time_remaining2_Simon.status === PsychoJS.Status.STARTED) {
      // update params
      prac_time_remaining2_Simon.setProgress(timeRemaining, false);
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_time_remaining2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_time_remaining2_Simon.tStop = t;  // not accounting for scr refresh
      prac_time_remaining2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_time_remaining2_Simon.status = PsychoJS.Status.FINISHED;
      prac_time_remaining2_Simon.setAutoDraw(false);
    }
    
    
    // *prac_score_heading2_Simon* updates
    if (t >= 0.0 && prac_score_heading2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_heading2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_score_heading2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_score_heading2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_score_heading2_Simon is active this frame...
    if (prac_score_heading2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_heading2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_heading2_Simon.tStop = t;  // not accounting for scr refresh
      prac_score_heading2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_heading2_Simon.status = PsychoJS.Status.FINISHED;
      prac_score_heading2_Simon.setAutoDraw(false);
    }
    
    
    // *prac_score_value2_Simon* updates
    if (t >= 0.0 && prac_score_value2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_value2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_score_value2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_score_value2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_score_value2_Simon is active this frame...
    if (prac_score_value2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_value2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_value2_Simon.tStop = t;  // not accounting for scr refresh
      prac_score_value2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_value2_Simon.status = PsychoJS.Status.FINISHED;
      prac_score_value2_Simon.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    tooSlow_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function tooSlow_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'tooSlow_Simon' ---
    tooSlow_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    if (routineForceEnded) {
        routineTimer.reset();} else if (tooSlow_SimonMaxDurationReached) {
        tooSlow_SimonClock.add(tooSlow_SimonMaxDuration);
    } else {
        tooSlow_SimonClock.add(1.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_feedback_SimonMaxDurationReached;
var prac_feedback_SimonMaxDuration;
var prac_feedback_SimonComponents;
function prac_feedback_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_feedback_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_feedback_SimonClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    prac_feedback_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    prac_stim1_feedback_Simon.setImage(stim);
    prac_stim2_feedback_Simon.setImage(stim2);
    prac_resp1_feedback_Simon.setImage(resp1);
    prac_resp2_feedback_Simon.setImage(resp2);
    // Run 'Begin Routine' code from prac_feedback_data_Simon
    RESP = prac_resp_Simon.keys;
    RT = prac_resp_Simon.rt;
    Trial += 1;
    if (((trialClock.getTime() <= prac_time) && (time_out === 0))) {
        psychoJS.experiment.addData("RESP", RESP);
        psychoJS.experiment.addData("RT", RT);
        psychoJS.experiment.addData("Timed Out", time_out);
        if ((RESP === CRESP)) {
            ACC = 1;
            feedback_txt = "Correct!";
            score += 1;
            score_feedback = "Score +1";
            correct_sound.setVolume(1);
            correct_sound.play();
        } else {
            ACC = 0;
            feedback_txt = "Incorrect!";
            score -= 1;
            score_feedback = "Score -1";
            incorrect_sound.setVolume(1);
            incorrect_sound.play();
        }
    }
    if ((trialClock.getTime() <= prac_time)) {
        psychoJS.experiment.addData("Trial", Trial);
    }
    
    prac_feedback_text_Simon.setText(feedback_txt);
    prac_feedback_text2_Simon.setText(score_feedback);
    prac_feedback1_Simon.setImage(feedback1);
    prac_feedback2_Simon.setImage(feedback2);
    prac_score_value3_Simon.setText(score);
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((time_out == 1));
    maxDurationReached = false
    prac_feedback_SimonMaxDuration = null
    // keep track of which components have finished
    prac_feedback_SimonComponents = [];
    prac_feedback_SimonComponents.push(prac_stim1_feedback_Simon);
    prac_feedback_SimonComponents.push(prac_stim2_feedback_Simon);
    prac_feedback_SimonComponents.push(prac_resp1_feedback_Simon);
    prac_feedback_SimonComponents.push(prac_resp2_feedback_Simon);
    prac_feedback_SimonComponents.push(prac_feedback_text_Simon);
    prac_feedback_SimonComponents.push(prac_feedback_text2_Simon);
    prac_feedback_SimonComponents.push(prac_feedback1_Simon);
    prac_feedback_SimonComponents.push(prac_feedback2_Simon);
    prac_feedback_SimonComponents.push(prac_score_heading3_Simon);
    prac_feedback_SimonComponents.push(prac_score_value3_Simon);
    prac_feedback_SimonComponents.push(prac_time_remaining3_Simon);
    
    prac_feedback_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_feedback_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_feedback_Simon' ---
    // get current time
    t = prac_feedback_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from prac_timer3_Simon
    if (trialClock.getTime() > prac_time) {
        continueRoutine = false;
        practice_loop_Simon.finished = true;
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / prac_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *prac_stim1_feedback_Simon* updates
    if (t >= 0 && prac_stim1_feedback_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_stim1_feedback_Simon.tStart = t;  // (not accounting for frame time here)
      prac_stim1_feedback_Simon.frameNStart = frameN;  // exact frame index
      
      prac_stim1_feedback_Simon.setAutoDraw(true);
    }
    
    
    // if prac_stim1_feedback_Simon is active this frame...
    if (prac_stim1_feedback_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_stim1_feedback_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_stim1_feedback_Simon.tStop = t;  // not accounting for scr refresh
      prac_stim1_feedback_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_stim1_feedback_Simon.status = PsychoJS.Status.FINISHED;
      prac_stim1_feedback_Simon.setAutoDraw(false);
    }
    
    
    // *prac_stim2_feedback_Simon* updates
    if (t >= 0 && prac_stim2_feedback_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_stim2_feedback_Simon.tStart = t;  // (not accounting for frame time here)
      prac_stim2_feedback_Simon.frameNStart = frameN;  // exact frame index
      
      prac_stim2_feedback_Simon.setAutoDraw(true);
    }
    
    
    // if prac_stim2_feedback_Simon is active this frame...
    if (prac_stim2_feedback_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_stim2_feedback_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_stim2_feedback_Simon.tStop = t;  // not accounting for scr refresh
      prac_stim2_feedback_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_stim2_feedback_Simon.status = PsychoJS.Status.FINISHED;
      prac_stim2_feedback_Simon.setAutoDraw(false);
    }
    
    
    // *prac_resp1_feedback_Simon* updates
    if (t >= 0.0 && prac_resp1_feedback_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp1_feedback_Simon.tStart = t;  // (not accounting for frame time here)
      prac_resp1_feedback_Simon.frameNStart = frameN;  // exact frame index
      
      prac_resp1_feedback_Simon.setAutoDraw(true);
    }
    
    
    // if prac_resp1_feedback_Simon is active this frame...
    if (prac_resp1_feedback_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_resp1_feedback_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_resp1_feedback_Simon.tStop = t;  // not accounting for scr refresh
      prac_resp1_feedback_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_resp1_feedback_Simon.status = PsychoJS.Status.FINISHED;
      prac_resp1_feedback_Simon.setAutoDraw(false);
    }
    
    
    // *prac_resp2_feedback_Simon* updates
    if (t >= 0.0 && prac_resp2_feedback_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_resp2_feedback_Simon.tStart = t;  // (not accounting for frame time here)
      prac_resp2_feedback_Simon.frameNStart = frameN;  // exact frame index
      
      prac_resp2_feedback_Simon.setAutoDraw(true);
    }
    
    
    // if prac_resp2_feedback_Simon is active this frame...
    if (prac_resp2_feedback_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_resp2_feedback_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_resp2_feedback_Simon.tStop = t;  // not accounting for scr refresh
      prac_resp2_feedback_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_resp2_feedback_Simon.status = PsychoJS.Status.FINISHED;
      prac_resp2_feedback_Simon.setAutoDraw(false);
    }
    
    
    // *prac_feedback_text_Simon* updates
    if (t >= 0.0 && prac_feedback_text_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback_text_Simon.tStart = t;  // (not accounting for frame time here)
      prac_feedback_text_Simon.frameNStart = frameN;  // exact frame index
      
      prac_feedback_text_Simon.setAutoDraw(true);
    }
    
    
    // if prac_feedback_text_Simon is active this frame...
    if (prac_feedback_text_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback_text_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback_text_Simon.tStop = t;  // not accounting for scr refresh
      prac_feedback_text_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback_text_Simon.status = PsychoJS.Status.FINISHED;
      prac_feedback_text_Simon.setAutoDraw(false);
    }
    
    
    // *prac_feedback_text2_Simon* updates
    if (t >= 0.0 && prac_feedback_text2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback_text2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_feedback_text2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_feedback_text2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_feedback_text2_Simon is active this frame...
    if (prac_feedback_text2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback_text2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback_text2_Simon.tStop = t;  // not accounting for scr refresh
      prac_feedback_text2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback_text2_Simon.status = PsychoJS.Status.FINISHED;
      prac_feedback_text2_Simon.setAutoDraw(false);
    }
    
    
    // *prac_feedback1_Simon* updates
    if (t >= 0.0 && prac_feedback1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_feedback1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_feedback1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_feedback1_Simon is active this frame...
    if (prac_feedback1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback1_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback1_Simon.tStop = t;  // not accounting for scr refresh
      prac_feedback1_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback1_Simon.status = PsychoJS.Status.FINISHED;
      prac_feedback1_Simon.setAutoDraw(false);
    }
    
    
    // *prac_feedback2_Simon* updates
    if (t >= 0.0 && prac_feedback2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_feedback2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_feedback2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_feedback2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_feedback2_Simon is active this frame...
    if (prac_feedback2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_feedback2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_feedback2_Simon.tStop = t;  // not accounting for scr refresh
      prac_feedback2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_feedback2_Simon.status = PsychoJS.Status.FINISHED;
      prac_feedback2_Simon.setAutoDraw(false);
    }
    
    
    // *prac_score_heading3_Simon* updates
    if (t >= 0.0 && prac_score_heading3_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_heading3_Simon.tStart = t;  // (not accounting for frame time here)
      prac_score_heading3_Simon.frameNStart = frameN;  // exact frame index
      
      prac_score_heading3_Simon.setAutoDraw(true);
    }
    
    
    // if prac_score_heading3_Simon is active this frame...
    if (prac_score_heading3_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_heading3_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_heading3_Simon.tStop = t;  // not accounting for scr refresh
      prac_score_heading3_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_heading3_Simon.status = PsychoJS.Status.FINISHED;
      prac_score_heading3_Simon.setAutoDraw(false);
    }
    
    
    // *prac_score_value3_Simon* updates
    if (t >= 0.0 && prac_score_value3_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_score_value3_Simon.tStart = t;  // (not accounting for frame time here)
      prac_score_value3_Simon.frameNStart = frameN;  // exact frame index
      
      prac_score_value3_Simon.setAutoDraw(true);
    }
    
    
    // if prac_score_value3_Simon is active this frame...
    if (prac_score_value3_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_score_value3_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_score_value3_Simon.tStop = t;  // not accounting for scr refresh
      prac_score_value3_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_score_value3_Simon.status = PsychoJS.Status.FINISHED;
      prac_score_value3_Simon.setAutoDraw(false);
    }
    
    
    // *prac_time_remaining3_Simon* updates
    if (t >= 0 && prac_time_remaining3_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      prac_time_remaining3_Simon.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      prac_time_remaining3_Simon.tStart = t;  // (not accounting for frame time here)
      prac_time_remaining3_Simon.frameNStart = frameN;  // exact frame index
      
      prac_time_remaining3_Simon.setAutoDraw(true);
    }
    
    
    // if prac_time_remaining3_Simon is active this frame...
    if (prac_time_remaining3_Simon.status === PsychoJS.Status.STARTED) {
      // update params
      prac_time_remaining3_Simon.setProgress(timeRemaining, false);
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (prac_time_remaining3_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      prac_time_remaining3_Simon.tStop = t;  // not accounting for scr refresh
      prac_time_remaining3_Simon.frameNStop = frameN;  // exact frame index
      // update status
      prac_time_remaining3_Simon.status = PsychoJS.Status.FINISHED;
      prac_time_remaining3_Simon.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_feedback_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_feedback_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_feedback_Simon' ---
    prac_feedback_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from prac_feedback_data_Simon
    if (((trialClock.getTime() <= prac_time) && (time_out === 0))) {
        psychoJS.experiment.addData("Score", score);
        psychoJS.experiment.addData("ACC", ACC);
        psychoJS.experiment.addData("PRACRIT", "Prac");
        psychoJS.experiment.addData("Task", "Simon");
    }
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (prac_feedback_SimonMaxDurationReached) {
        prac_feedback_SimonClock.add(prac_feedback_SimonMaxDuration);
    } else {
        prac_feedback_SimonClock.add(1.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var pass_or_fail_SimonMaxDurationReached;
var pass_or_fail_SimonMaxDuration;
var pass_or_fail_SimonComponents;
function pass_or_fail_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'pass_or_fail_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    pass_or_fail_SimonClock.reset();
    routineTimer.reset();
    pass_or_fail_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from pass_fail_Simon
    if ((score >= prac_MinScore)) {
        pass_prac = 1;
        prac_repeat_Simon.finished = true;
    } else {
        pass_prac = 0;
    }
    
    pass_or_fail_SimonMaxDuration = null
    // keep track of which components have finished
    pass_or_fail_SimonComponents = [];
    
    pass_or_fail_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function pass_or_fail_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'pass_or_fail_Simon' ---
    // get current time
    t = pass_or_fail_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    pass_or_fail_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function pass_or_fail_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'pass_or_fail_Simon' ---
    pass_or_fail_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // the Routine "pass_or_fail_Simon" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_failed_SimonMaxDurationReached;
var _prac_failed_key_Simon_allKeys;
var prac_failed_SimonMaxDuration;
var prac_failed_SimonComponents;
function prac_failed_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_failed_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_failed_SimonClock.reset();
    routineTimer.reset();
    prac_failed_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    // Run 'Begin Routine' code from reset_prac_loop_Simon
    score = 0;
    Trial = 0;
    
    prac_failed_stim1_Simon.setImage('stim/Blank.png');
    prac_failed_stim2_Simon.setImage('stim/Left_Arrow.png');
    prac_failed_key_Simon.keys = undefined;
    prac_failed_key_Simon.rt = undefined;
    _prac_failed_key_Simon_allKeys = [];
    // skip this Routine if its 'Skip if' condition is True
    continueRoutine = continueRoutine && !((pass_prac == 1));
    maxDurationReached = false
    prac_failed_SimonMaxDuration = null
    // keep track of which components have finished
    prac_failed_SimonComponents = [];
    prac_failed_SimonComponents.push(prac_failed_instructions1_Simon);
    prac_failed_SimonComponents.push(prac_failed_instructions2_Simon);
    prac_failed_SimonComponents.push(prac_failed_instructions3_Simon);
    prac_failed_SimonComponents.push(prac_failed_instructions4_Simon);
    prac_failed_SimonComponents.push(prac_failed_stim1_Simon);
    prac_failed_SimonComponents.push(prac_failed_stim2_Simon);
    prac_failed_SimonComponents.push(prac_failed_resp1_Simon);
    prac_failed_SimonComponents.push(prac_failed_resp2_Simon);
    prac_failed_SimonComponents.push(prac_failed_feedback1_Simon);
    prac_failed_SimonComponents.push(prac_failed_feedback2_Simon);
    prac_failed_SimonComponents.push(prac_failed_key_Simon);
    
    prac_failed_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_failed_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_failed_Simon' ---
    // get current time
    t = prac_failed_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *prac_failed_instructions1_Simon* updates
    if (t >= 0.0 && prac_failed_instructions1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions1_Simon is active this frame...
    if (prac_failed_instructions1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions2_Simon* updates
    if (t >= 0.0 && prac_failed_instructions2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions2_Simon is active this frame...
    if (prac_failed_instructions2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions3_Simon* updates
    if (t >= 0.0 && prac_failed_instructions3_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions3_Simon.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions3_Simon.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions3_Simon.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions3_Simon is active this frame...
    if (prac_failed_instructions3_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_instructions4_Simon* updates
    if (t >= 0.0 && prac_failed_instructions4_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_instructions4_Simon.tStart = t;  // (not accounting for frame time here)
      prac_failed_instructions4_Simon.frameNStart = frameN;  // exact frame index
      
      prac_failed_instructions4_Simon.setAutoDraw(true);
    }
    
    
    // if prac_failed_instructions4_Simon is active this frame...
    if (prac_failed_instructions4_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_stim1_Simon* updates
    if (t >= 0 && prac_failed_stim1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_stim1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_failed_stim1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_failed_stim1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_failed_stim1_Simon is active this frame...
    if (prac_failed_stim1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_stim2_Simon* updates
    if (t >= 0 && prac_failed_stim2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_stim2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_failed_stim2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_failed_stim2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_failed_stim2_Simon is active this frame...
    if (prac_failed_stim2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_resp1_Simon* updates
    if (t >= 0.0 && prac_failed_resp1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_resp1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_failed_resp1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_failed_resp1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_failed_resp1_Simon is active this frame...
    if (prac_failed_resp1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_resp2_Simon* updates
    if (t >= 0.0 && prac_failed_resp2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_resp2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_failed_resp2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_failed_resp2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_failed_resp2_Simon is active this frame...
    if (prac_failed_resp2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_feedback1_Simon* updates
    if (t >= 0.0 && prac_failed_feedback1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_feedback1_Simon.tStart = t;  // (not accounting for frame time here)
      prac_failed_feedback1_Simon.frameNStart = frameN;  // exact frame index
      
      prac_failed_feedback1_Simon.setAutoDraw(true);
    }
    
    
    // if prac_failed_feedback1_Simon is active this frame...
    if (prac_failed_feedback1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_feedback2_Simon* updates
    if (t >= 0.0 && prac_failed_feedback2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_feedback2_Simon.tStart = t;  // (not accounting for frame time here)
      prac_failed_feedback2_Simon.frameNStart = frameN;  // exact frame index
      
      prac_failed_feedback2_Simon.setAutoDraw(true);
    }
    
    
    // if prac_failed_feedback2_Simon is active this frame...
    if (prac_failed_feedback2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *prac_failed_key_Simon* updates
    if (t >= 3 && prac_failed_key_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      prac_failed_key_Simon.tStart = t;  // (not accounting for frame time here)
      prac_failed_key_Simon.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      prac_failed_key_Simon.clock.reset();
      prac_failed_key_Simon.start();
    }
    
    // if prac_failed_key_Simon is active this frame...
    if (prac_failed_key_Simon.status === PsychoJS.Status.STARTED) {
      let theseKeys = prac_failed_key_Simon.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _prac_failed_key_Simon_allKeys = _prac_failed_key_Simon_allKeys.concat(theseKeys);
      if (_prac_failed_key_Simon_allKeys.length > 0) {
        prac_failed_key_Simon.keys = _prac_failed_key_Simon_allKeys[_prac_failed_key_Simon_allKeys.length - 1].name;  // just the last key pressed
        prac_failed_key_Simon.rt = _prac_failed_key_Simon_allKeys[_prac_failed_key_Simon_allKeys.length - 1].rt;
        prac_failed_key_Simon.duration = _prac_failed_key_Simon_allKeys[_prac_failed_key_Simon_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_failed_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_failed_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_failed_Simon' ---
    prac_failed_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    prac_failed_key_Simon.stop();
    // the Routine "prac_failed_Simon" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var prac_passed_SimonMaxDurationReached;
var _begin_crit_Simon_allKeys;
var prac_passed_SimonMaxDuration;
var prac_passed_SimonComponents;
function prac_passed_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'prac_passed_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    prac_passed_SimonClock.reset();
    routineTimer.reset();
    prac_passed_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    crit_example_stim1_Simon.setImage('stim/Right_Arrow.png');
    crit_example_stim2_Simon.setImage('stim/Blank.png');
    // Run 'Begin Routine' code from reset_score_Simon
    score = 0;
    Trial = 0;
    
    begin_crit_Simon.keys = undefined;
    begin_crit_Simon.rt = undefined;
    _begin_crit_Simon_allKeys = [];
    prac_passed_SimonMaxDuration = null
    // keep track of which components have finished
    prac_passed_SimonComponents = [];
    prac_passed_SimonComponents.push(crit_instructions1_Simon);
    prac_passed_SimonComponents.push(crit_instructions2_Simon);
    prac_passed_SimonComponents.push(crit_instructions3_Simon);
    prac_passed_SimonComponents.push(crit_instructions4_Simon);
    prac_passed_SimonComponents.push(crit_example_stim1_Simon);
    prac_passed_SimonComponents.push(crit_example_stim2_Simon);
    prac_passed_SimonComponents.push(crit_example_resp1_Simon);
    prac_passed_SimonComponents.push(crit_example_resp2_Simon);
    prac_passed_SimonComponents.push(crit_example_feedback1_Simon);
    prac_passed_SimonComponents.push(crit_example_feedback2_Simon);
    prac_passed_SimonComponents.push(begin_crit_Simon);
    
    prac_passed_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function prac_passed_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'prac_passed_Simon' ---
    // get current time
    t = prac_passed_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *crit_instructions1_Simon* updates
    if (t >= 0.0 && crit_instructions1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions1_Simon.tStart = t;  // (not accounting for frame time here)
      crit_instructions1_Simon.frameNStart = frameN;  // exact frame index
      
      crit_instructions1_Simon.setAutoDraw(true);
    }
    
    
    // if crit_instructions1_Simon is active this frame...
    if (crit_instructions1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions2_Simon* updates
    if (t >= 0.0 && crit_instructions2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions2_Simon.tStart = t;  // (not accounting for frame time here)
      crit_instructions2_Simon.frameNStart = frameN;  // exact frame index
      
      crit_instructions2_Simon.setAutoDraw(true);
    }
    
    
    // if crit_instructions2_Simon is active this frame...
    if (crit_instructions2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions3_Simon* updates
    if (t >= 0.0 && crit_instructions3_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions3_Simon.tStart = t;  // (not accounting for frame time here)
      crit_instructions3_Simon.frameNStart = frameN;  // exact frame index
      
      crit_instructions3_Simon.setAutoDraw(true);
    }
    
    
    // if crit_instructions3_Simon is active this frame...
    if (crit_instructions3_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_instructions4_Simon* updates
    if (t >= 0.0 && crit_instructions4_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_instructions4_Simon.tStart = t;  // (not accounting for frame time here)
      crit_instructions4_Simon.frameNStart = frameN;  // exact frame index
      
      crit_instructions4_Simon.setAutoDraw(true);
    }
    
    
    // if crit_instructions4_Simon is active this frame...
    if (crit_instructions4_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_stim1_Simon* updates
    if (t >= 0 && crit_example_stim1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_stim1_Simon.tStart = t;  // (not accounting for frame time here)
      crit_example_stim1_Simon.frameNStart = frameN;  // exact frame index
      
      crit_example_stim1_Simon.setAutoDraw(true);
    }
    
    
    // if crit_example_stim1_Simon is active this frame...
    if (crit_example_stim1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_stim2_Simon* updates
    if (t >= 0 && crit_example_stim2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_stim2_Simon.tStart = t;  // (not accounting for frame time here)
      crit_example_stim2_Simon.frameNStart = frameN;  // exact frame index
      
      crit_example_stim2_Simon.setAutoDraw(true);
    }
    
    
    // if crit_example_stim2_Simon is active this frame...
    if (crit_example_stim2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_resp1_Simon* updates
    if (t >= 0.0 && crit_example_resp1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_resp1_Simon.tStart = t;  // (not accounting for frame time here)
      crit_example_resp1_Simon.frameNStart = frameN;  // exact frame index
      
      crit_example_resp1_Simon.setAutoDraw(true);
    }
    
    
    // if crit_example_resp1_Simon is active this frame...
    if (crit_example_resp1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_resp2_Simon* updates
    if (t >= 0.0 && crit_example_resp2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_resp2_Simon.tStart = t;  // (not accounting for frame time here)
      crit_example_resp2_Simon.frameNStart = frameN;  // exact frame index
      
      crit_example_resp2_Simon.setAutoDraw(true);
    }
    
    
    // if crit_example_resp2_Simon is active this frame...
    if (crit_example_resp2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_feedback1_Simon* updates
    if (t >= 0.0 && crit_example_feedback1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_feedback1_Simon.tStart = t;  // (not accounting for frame time here)
      crit_example_feedback1_Simon.frameNStart = frameN;  // exact frame index
      
      crit_example_feedback1_Simon.setAutoDraw(true);
    }
    
    
    // if crit_example_feedback1_Simon is active this frame...
    if (crit_example_feedback1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_example_feedback2_Simon* updates
    if (t >= 0.0 && crit_example_feedback2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_example_feedback2_Simon.tStart = t;  // (not accounting for frame time here)
      crit_example_feedback2_Simon.frameNStart = frameN;  // exact frame index
      
      crit_example_feedback2_Simon.setAutoDraw(true);
    }
    
    
    // if crit_example_feedback2_Simon is active this frame...
    if (crit_example_feedback2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *begin_crit_Simon* updates
    if (t >= 3 && begin_crit_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      begin_crit_Simon.tStart = t;  // (not accounting for frame time here)
      begin_crit_Simon.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      begin_crit_Simon.clock.reset();
      begin_crit_Simon.start();
    }
    
    // if begin_crit_Simon is active this frame...
    if (begin_crit_Simon.status === PsychoJS.Status.STARTED) {
      let theseKeys = begin_crit_Simon.getKeys({
        keyList: typeof 'space' === 'string' ? ['space'] : 'space', 
        waitRelease: false
      });
      _begin_crit_Simon_allKeys = _begin_crit_Simon_allKeys.concat(theseKeys);
      if (_begin_crit_Simon_allKeys.length > 0) {
        begin_crit_Simon.keys = _begin_crit_Simon_allKeys[_begin_crit_Simon_allKeys.length - 1].name;  // just the last key pressed
        begin_crit_Simon.rt = _begin_crit_Simon_allKeys[_begin_crit_Simon_allKeys.length - 1].rt;
        begin_crit_Simon.duration = _begin_crit_Simon_allKeys[_begin_crit_Simon_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    prac_passed_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function prac_passed_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'prac_passed_Simon' ---
    prac_passed_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    begin_crit_Simon.stop();
    // the Routine "prac_passed_Simon" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var crit_countdown_SimonMaxDurationReached;
var crit_countdown_SimonMaxDuration;
var crit_countdown_SimonComponents;
function crit_countdown_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'crit_countdown_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    crit_countdown_SimonClock.reset(routineTimer.getTime());
    routineTimer.add(3.000000);
    crit_countdown_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    crit_countdown_SimonMaxDuration = null
    // keep track of which components have finished
    crit_countdown_SimonComponents = [];
    crit_countdown_SimonComponents.push(critCount3_Simon);
    crit_countdown_SimonComponents.push(critCount2_Simon);
    crit_countdown_SimonComponents.push(critCount1_Simon);
    crit_countdown_SimonComponents.push(critCount_heading_Simon);
    
    crit_countdown_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function crit_countdown_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'crit_countdown_Simon' ---
    // get current time
    t = crit_countdown_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    
    // *critCount3_Simon* updates
    if (t >= 0.0 && critCount3_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount3_Simon.tStart = t;  // (not accounting for frame time here)
      critCount3_Simon.frameNStart = frameN;  // exact frame index
      
      critCount3_Simon.setAutoDraw(true);
    }
    
    
    // if critCount3_Simon is active this frame...
    if (critCount3_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount3_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount3_Simon.tStop = t;  // not accounting for scr refresh
      critCount3_Simon.frameNStop = frameN;  // exact frame index
      // update status
      critCount3_Simon.status = PsychoJS.Status.FINISHED;
      critCount3_Simon.setAutoDraw(false);
    }
    
    
    // *critCount2_Simon* updates
    if (t >= 1.0 && critCount2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount2_Simon.tStart = t;  // (not accounting for frame time here)
      critCount2_Simon.frameNStart = frameN;  // exact frame index
      
      critCount2_Simon.setAutoDraw(true);
    }
    
    
    // if critCount2_Simon is active this frame...
    if (critCount2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 1.0 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount2_Simon.tStop = t;  // not accounting for scr refresh
      critCount2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      critCount2_Simon.status = PsychoJS.Status.FINISHED;
      critCount2_Simon.setAutoDraw(false);
    }
    
    
    // *critCount1_Simon* updates
    if (t >= 2 && critCount1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount1_Simon.tStart = t;  // (not accounting for frame time here)
      critCount1_Simon.frameNStart = frameN;  // exact frame index
      
      critCount1_Simon.setAutoDraw(true);
    }
    
    
    // if critCount1_Simon is active this frame...
    if (critCount1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 2 + 1.0 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount1_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount1_Simon.tStop = t;  // not accounting for scr refresh
      critCount1_Simon.frameNStop = frameN;  // exact frame index
      // update status
      critCount1_Simon.status = PsychoJS.Status.FINISHED;
      critCount1_Simon.setAutoDraw(false);
    }
    
    
    // *critCount_heading_Simon* updates
    if (t >= 0.0 && critCount_heading_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      critCount_heading_Simon.tStart = t;  // (not accounting for frame time here)
      critCount_heading_Simon.frameNStart = frameN;  // exact frame index
      
      critCount_heading_Simon.setAutoDraw(true);
    }
    
    
    // if critCount_heading_Simon is active this frame...
    if (critCount_heading_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 3 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (critCount_heading_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      critCount_heading_Simon.tStop = t;  // not accounting for scr refresh
      critCount_heading_Simon.frameNStop = frameN;  // exact frame index
      // update status
      critCount_heading_Simon.status = PsychoJS.Status.FINISHED;
      critCount_heading_Simon.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    crit_countdown_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function crit_countdown_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'crit_countdown_Simon' ---
    crit_countdown_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from trialClock_Simon2
    trialClock.reset();
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (crit_countdown_SimonMaxDurationReached) {
        crit_countdown_SimonClock.add(crit_countdown_SimonMaxDuration);
    } else {
        crit_countdown_SimonClock.add(3.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var crit_trials_SimonMaxDurationReached;
var _crit_resp_Simon_allKeys;
var crit_trials_SimonMaxDuration;
var crit_trials_SimonComponents;
function crit_trials_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'crit_trials_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    crit_trials_SimonClock.reset();
    routineTimer.reset();
    crit_trials_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    crit_stim1_Simon.setImage(stim);
    crit_stim2_Simon.setImage(stim2);
    crit_resp1_Simon.setImage(resp1);
    crit_resp2_Simon.setImage(resp2);
    crit_resp_Simon.keys = undefined;
    crit_resp_Simon.rt = undefined;
    _crit_resp_Simon_allKeys = [];
    crit_score_value_Simon.setText(score);
    crit_trials_SimonMaxDuration = null
    // keep track of which components have finished
    crit_trials_SimonComponents = [];
    crit_trials_SimonComponents.push(crit_stim1_Simon);
    crit_trials_SimonComponents.push(crit_stim2_Simon);
    crit_trials_SimonComponents.push(crit_resp1_Simon);
    crit_trials_SimonComponents.push(crit_resp2_Simon);
    crit_trials_SimonComponents.push(crit_resp_Simon);
    crit_trials_SimonComponents.push(crit_score_heading_Simon);
    crit_trials_SimonComponents.push(crit_score_value_Simon);
    crit_trials_SimonComponents.push(crit_time_remaining1_Simon);
    
    crit_trials_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function crit_trials_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'crit_trials_Simon' ---
    // get current time
    t = crit_trials_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from crit_timer_Simon
    if (trialClock.getTime() > crit_time) {
        continueRoutine = false;
        critical_loop_Simon.finished = true;
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / crit_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *crit_stim1_Simon* updates
    if (t >= 0 && crit_stim1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_stim1_Simon.tStart = t;  // (not accounting for frame time here)
      crit_stim1_Simon.frameNStart = frameN;  // exact frame index
      
      crit_stim1_Simon.setAutoDraw(true);
    }
    
    
    // if crit_stim1_Simon is active this frame...
    if (crit_stim1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_stim2_Simon* updates
    if (t >= 0 && crit_stim2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_stim2_Simon.tStart = t;  // (not accounting for frame time here)
      crit_stim2_Simon.frameNStart = frameN;  // exact frame index
      
      crit_stim2_Simon.setAutoDraw(true);
    }
    
    
    // if crit_stim2_Simon is active this frame...
    if (crit_stim2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_resp1_Simon* updates
    if (t >= 0.0 && crit_resp1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp1_Simon.tStart = t;  // (not accounting for frame time here)
      crit_resp1_Simon.frameNStart = frameN;  // exact frame index
      
      crit_resp1_Simon.setAutoDraw(true);
    }
    
    
    // if crit_resp1_Simon is active this frame...
    if (crit_resp1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_resp2_Simon* updates
    if (t >= 0.0 && crit_resp2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp2_Simon.tStart = t;  // (not accounting for frame time here)
      crit_resp2_Simon.frameNStart = frameN;  // exact frame index
      
      crit_resp2_Simon.setAutoDraw(true);
    }
    
    
    // if crit_resp2_Simon is active this frame...
    if (crit_resp2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_resp_Simon* updates
    if (t >= 0.0 && crit_resp_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp_Simon.tStart = t;  // (not accounting for frame time here)
      crit_resp_Simon.frameNStart = frameN;  // exact frame index
      
      // keyboard checking is just starting
      crit_resp_Simon.clock.reset();
      crit_resp_Simon.start();
    }
    
    // if crit_resp_Simon is active this frame...
    if (crit_resp_Simon.status === PsychoJS.Status.STARTED) {
      let theseKeys = crit_resp_Simon.getKeys({
        keyList: typeof ['q','p'] === 'string' ? [['q','p']] : ['q','p'], 
        waitRelease: false
      });
      _crit_resp_Simon_allKeys = _crit_resp_Simon_allKeys.concat(theseKeys);
      if (_crit_resp_Simon_allKeys.length > 0) {
        crit_resp_Simon.keys = _crit_resp_Simon_allKeys[_crit_resp_Simon_allKeys.length - 1].name;  // just the last key pressed
        crit_resp_Simon.rt = _crit_resp_Simon_allKeys[_crit_resp_Simon_allKeys.length - 1].rt;
        crit_resp_Simon.duration = _crit_resp_Simon_allKeys[_crit_resp_Simon_allKeys.length - 1].duration;
        // a response ends the routine
        continueRoutine = false;
      }
    }
    
    
    // *crit_score_heading_Simon* updates
    if (t >= 0.0 && crit_score_heading_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_heading_Simon.tStart = t;  // (not accounting for frame time here)
      crit_score_heading_Simon.frameNStart = frameN;  // exact frame index
      
      crit_score_heading_Simon.setAutoDraw(true);
    }
    
    
    // if crit_score_heading_Simon is active this frame...
    if (crit_score_heading_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_score_value_Simon* updates
    if (t >= 0.0 && crit_score_value_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_value_Simon.tStart = t;  // (not accounting for frame time here)
      crit_score_value_Simon.frameNStart = frameN;  // exact frame index
      
      crit_score_value_Simon.setAutoDraw(true);
    }
    
    
    // if crit_score_value_Simon is active this frame...
    if (crit_score_value_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *crit_time_remaining1_Simon* updates
    if (t >= 0 && crit_time_remaining1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      crit_time_remaining1_Simon.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      crit_time_remaining1_Simon.tStart = t;  // (not accounting for frame time here)
      crit_time_remaining1_Simon.frameNStart = frameN;  // exact frame index
      
      crit_time_remaining1_Simon.setAutoDraw(true);
    }
    
    
    // if crit_time_remaining1_Simon is active this frame...
    if (crit_time_remaining1_Simon.status === PsychoJS.Status.STARTED) {
      // update params
      crit_time_remaining1_Simon.setProgress(timeRemaining, false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    crit_trials_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function crit_trials_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'crit_trials_Simon' ---
    crit_trials_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    crit_resp_Simon.stop();
    // the Routine "crit_trials_Simon" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var crit_feedback_SimonMaxDurationReached;
var crit_feedback_SimonMaxDuration;
var crit_feedback_SimonComponents;
function crit_feedback_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'crit_feedback_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    crit_feedback_SimonClock.reset(routineTimer.getTime());
    routineTimer.add(1.000000);
    crit_feedback_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    crit_stim1_feedback_Simon.setImage(stim);
    crit_stim2_feedback_Simon.setImage(stim2);
    crit_resp1_feedback_Simon.setImage(resp1);
    crit_resp2_feedback_Simon.setImage(resp2);
    // Run 'Begin Routine' code from crit_feedback_data_Simon
    RESP = crit_resp_Simon.keys;
    RT = crit_resp_Simon.rt;
    Trial += 1;
    if ((trialClock.getTime() <= crit_time)) {
        if ((RESP === CRESP)) {
            ACC = 1;
            feedback_txt = "Correct!";
            score += 1;
            score_feedback = "Score +1";
            correct_sound.setVolume(1);
            correct_sound.play();
        } else {
            ACC = 0;
            feedback_txt = "Incorrect!";
            score -= 1;
            score_feedback = "Score -1";
            incorrect_sound.setVolume(1);
            incorrect_sound.play();
        }
    }
    if ((trialClock.getTime() <= crit_time)) {
        psychoJS.experiment.addData("Trial", Trial);
        psychoJS.experiment.addData("RESP", RESP);
        psychoJS.experiment.addData("RT", RT);
        psychoJS.experiment.addData("Score", score);
        psychoJS.experiment.addData("ACC", ACC);
        psychoJS.experiment.addData("PRACRIT", "Crit");
        psychoJS.experiment.addData("Task", "Simon");
    }
    
    crit_feedback_text_Simon.setText(feedback_txt);
    crit_feedback_text2_Simon.setText(score_feedback);
    crit_feedback1_Simon.setImage(feedback1);
    crit_feedback2_Simon.setImage(feedback2);
    crit_score_value2_Simon.setText(score);
    crit_feedback_SimonMaxDuration = null
    // keep track of which components have finished
    crit_feedback_SimonComponents = [];
    crit_feedback_SimonComponents.push(crit_stim1_feedback_Simon);
    crit_feedback_SimonComponents.push(crit_stim2_feedback_Simon);
    crit_feedback_SimonComponents.push(crit_resp1_feedback_Simon);
    crit_feedback_SimonComponents.push(crit_resp2_feedback_Simon);
    crit_feedback_SimonComponents.push(crit_feedback_text_Simon);
    crit_feedback_SimonComponents.push(crit_feedback_text2_Simon);
    crit_feedback_SimonComponents.push(crit_feedback1_Simon);
    crit_feedback_SimonComponents.push(crit_feedback2_Simon);
    crit_feedback_SimonComponents.push(crit_score_heading2_Simon);
    crit_feedback_SimonComponents.push(crit_score_value2_Simon);
    crit_feedback_SimonComponents.push(crit_time_remaining2_Simon);
    
    crit_feedback_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function crit_feedback_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'crit_feedback_Simon' ---
    // get current time
    t = crit_feedback_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // Run 'Each Frame' code from crit_timer2_Simon
    if (trialClock.getTime() > crit_time) {
        continueRoutine = false; // stops current routine
        critical_loop_Simon.finished = true;  // ends the loop
    }
    // Time progress bar
    timeRemaining = 1 - (trialClock.getTime() / crit_time);
    if (timeRemaining < 0) {
        timeRemaining = 0;
    }
    
    // *crit_stim1_feedback_Simon* updates
    if (t >= 0 && crit_stim1_feedback_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_stim1_feedback_Simon.tStart = t;  // (not accounting for frame time here)
      crit_stim1_feedback_Simon.frameNStart = frameN;  // exact frame index
      
      crit_stim1_feedback_Simon.setAutoDraw(true);
    }
    
    
    // if crit_stim1_feedback_Simon is active this frame...
    if (crit_stim1_feedback_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_stim1_feedback_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_stim1_feedback_Simon.tStop = t;  // not accounting for scr refresh
      crit_stim1_feedback_Simon.frameNStop = frameN;  // exact frame index
      // update status
      crit_stim1_feedback_Simon.status = PsychoJS.Status.FINISHED;
      crit_stim1_feedback_Simon.setAutoDraw(false);
    }
    
    
    // *crit_stim2_feedback_Simon* updates
    if (t >= 0 && crit_stim2_feedback_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_stim2_feedback_Simon.tStart = t;  // (not accounting for frame time here)
      crit_stim2_feedback_Simon.frameNStart = frameN;  // exact frame index
      
      crit_stim2_feedback_Simon.setAutoDraw(true);
    }
    
    
    // if crit_stim2_feedback_Simon is active this frame...
    if (crit_stim2_feedback_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_stim2_feedback_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_stim2_feedback_Simon.tStop = t;  // not accounting for scr refresh
      crit_stim2_feedback_Simon.frameNStop = frameN;  // exact frame index
      // update status
      crit_stim2_feedback_Simon.status = PsychoJS.Status.FINISHED;
      crit_stim2_feedback_Simon.setAutoDraw(false);
    }
    
    
    // *crit_resp1_feedback_Simon* updates
    if (t >= 0.0 && crit_resp1_feedback_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp1_feedback_Simon.tStart = t;  // (not accounting for frame time here)
      crit_resp1_feedback_Simon.frameNStart = frameN;  // exact frame index
      
      crit_resp1_feedback_Simon.setAutoDraw(true);
    }
    
    
    // if crit_resp1_feedback_Simon is active this frame...
    if (crit_resp1_feedback_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_resp1_feedback_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_resp1_feedback_Simon.tStop = t;  // not accounting for scr refresh
      crit_resp1_feedback_Simon.frameNStop = frameN;  // exact frame index
      // update status
      crit_resp1_feedback_Simon.status = PsychoJS.Status.FINISHED;
      crit_resp1_feedback_Simon.setAutoDraw(false);
    }
    
    
    // *crit_resp2_feedback_Simon* updates
    if (t >= 0.0 && crit_resp2_feedback_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_resp2_feedback_Simon.tStart = t;  // (not accounting for frame time here)
      crit_resp2_feedback_Simon.frameNStart = frameN;  // exact frame index
      
      crit_resp2_feedback_Simon.setAutoDraw(true);
    }
    
    
    // if crit_resp2_feedback_Simon is active this frame...
    if (crit_resp2_feedback_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_resp2_feedback_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_resp2_feedback_Simon.tStop = t;  // not accounting for scr refresh
      crit_resp2_feedback_Simon.frameNStop = frameN;  // exact frame index
      // update status
      crit_resp2_feedback_Simon.status = PsychoJS.Status.FINISHED;
      crit_resp2_feedback_Simon.setAutoDraw(false);
    }
    
    
    // *crit_feedback_text_Simon* updates
    if (t >= 0.0 && crit_feedback_text_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback_text_Simon.tStart = t;  // (not accounting for frame time here)
      crit_feedback_text_Simon.frameNStart = frameN;  // exact frame index
      
      crit_feedback_text_Simon.setAutoDraw(true);
    }
    
    
    // if crit_feedback_text_Simon is active this frame...
    if (crit_feedback_text_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback_text_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback_text_Simon.tStop = t;  // not accounting for scr refresh
      crit_feedback_text_Simon.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback_text_Simon.status = PsychoJS.Status.FINISHED;
      crit_feedback_text_Simon.setAutoDraw(false);
    }
    
    
    // *crit_feedback_text2_Simon* updates
    if (t >= 0.0 && crit_feedback_text2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback_text2_Simon.tStart = t;  // (not accounting for frame time here)
      crit_feedback_text2_Simon.frameNStart = frameN;  // exact frame index
      
      crit_feedback_text2_Simon.setAutoDraw(true);
    }
    
    
    // if crit_feedback_text2_Simon is active this frame...
    if (crit_feedback_text2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback_text2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback_text2_Simon.tStop = t;  // not accounting for scr refresh
      crit_feedback_text2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback_text2_Simon.status = PsychoJS.Status.FINISHED;
      crit_feedback_text2_Simon.setAutoDraw(false);
    }
    
    
    // *crit_feedback1_Simon* updates
    if (t >= 0.0 && crit_feedback1_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback1_Simon.tStart = t;  // (not accounting for frame time here)
      crit_feedback1_Simon.frameNStart = frameN;  // exact frame index
      
      crit_feedback1_Simon.setAutoDraw(true);
    }
    
    
    // if crit_feedback1_Simon is active this frame...
    if (crit_feedback1_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback1_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback1_Simon.tStop = t;  // not accounting for scr refresh
      crit_feedback1_Simon.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback1_Simon.status = PsychoJS.Status.FINISHED;
      crit_feedback1_Simon.setAutoDraw(false);
    }
    
    
    // *crit_feedback2_Simon* updates
    if (t >= 0.0 && crit_feedback2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_feedback2_Simon.tStart = t;  // (not accounting for frame time here)
      crit_feedback2_Simon.frameNStart = frameN;  // exact frame index
      
      crit_feedback2_Simon.setAutoDraw(true);
    }
    
    
    // if crit_feedback2_Simon is active this frame...
    if (crit_feedback2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_feedback2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_feedback2_Simon.tStop = t;  // not accounting for scr refresh
      crit_feedback2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      crit_feedback2_Simon.status = PsychoJS.Status.FINISHED;
      crit_feedback2_Simon.setAutoDraw(false);
    }
    
    
    // *crit_score_heading2_Simon* updates
    if (t >= 0.0 && crit_score_heading2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_heading2_Simon.tStart = t;  // (not accounting for frame time here)
      crit_score_heading2_Simon.frameNStart = frameN;  // exact frame index
      
      crit_score_heading2_Simon.setAutoDraw(true);
    }
    
    
    // if crit_score_heading2_Simon is active this frame...
    if (crit_score_heading2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_score_heading2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_score_heading2_Simon.tStop = t;  // not accounting for scr refresh
      crit_score_heading2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      crit_score_heading2_Simon.status = PsychoJS.Status.FINISHED;
      crit_score_heading2_Simon.setAutoDraw(false);
    }
    
    
    // *crit_score_value2_Simon* updates
    if (t >= 0.0 && crit_score_value2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      crit_score_value2_Simon.tStart = t;  // (not accounting for frame time here)
      crit_score_value2_Simon.frameNStart = frameN;  // exact frame index
      
      crit_score_value2_Simon.setAutoDraw(true);
    }
    
    
    // if crit_score_value2_Simon is active this frame...
    if (crit_score_value2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    frameRemains = 0.0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_score_value2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_score_value2_Simon.tStop = t;  // not accounting for scr refresh
      crit_score_value2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      crit_score_value2_Simon.status = PsychoJS.Status.FINISHED;
      crit_score_value2_Simon.setAutoDraw(false);
    }
    
    
    // *crit_time_remaining2_Simon* updates
    if (t >= 0 && crit_time_remaining2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // update params
      crit_time_remaining2_Simon.setProgress(timeRemaining, false);
      // keep track of start time/frame for later
      crit_time_remaining2_Simon.tStart = t;  // (not accounting for frame time here)
      crit_time_remaining2_Simon.frameNStart = frameN;  // exact frame index
      
      crit_time_remaining2_Simon.setAutoDraw(true);
    }
    
    
    // if crit_time_remaining2_Simon is active this frame...
    if (crit_time_remaining2_Simon.status === PsychoJS.Status.STARTED) {
      // update params
      crit_time_remaining2_Simon.setProgress(timeRemaining, false);
    }
    
    frameRemains = 0 + 1 - psychoJS.window.monitorFramePeriod * 0.75;// most of one frame period left
    if (crit_time_remaining2_Simon.status === PsychoJS.Status.STARTED && t >= frameRemains) {
      // keep track of stop time/frame for later
      crit_time_remaining2_Simon.tStop = t;  // not accounting for scr refresh
      crit_time_remaining2_Simon.frameNStop = frameN;  // exact frame index
      // update status
      crit_time_remaining2_Simon.status = PsychoJS.Status.FINISHED;
      crit_time_remaining2_Simon.setAutoDraw(false);
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    crit_feedback_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine && routineTimer.getTime() > 0) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function crit_feedback_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'crit_feedback_Simon' ---
    crit_feedback_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // Run 'End Routine' code from crit_feedback_data_Simon
    if ((trialClock.getTime() <= crit_time)) {
        if (ACC) {
            if ((trial_type === "Fully_Congruent")) {
                Fully_Congruent_Correct += 1;
            }
            if ((trial_type === "Fully_Incongruent")) {
                Fully_Incongruent_Correct += 1;
            }
            if ((trial_type === "StimCongruent_RespIncongruent")) {
                StimCongruent_RespIncongruent_Correct += 1;
            }
            if ((trial_type === "StimIncongruent_RespCongruent")) {
                StimIncongruent_RespCongruent_Correct += 1;
            }
        } else {
            if ((! ACC)) {
                if ((trial_type === "Fully_Congruent")) {
                    Fully_Congruent_Incorrect += 1;
                }
                if ((trial_type === "Fully_Incongruent")) {
                    Fully_Incongruent_Incorrect += 1;
                }
                if ((trial_type === "StimCongruent_RespIncongruent")) {
                    StimCongruent_RespIncongruent_Incorrect += 1;
                }
                if ((trial_type === "StimIncongruent_RespCongruent")) {
                    StimIncongruent_RespCongruent_Incorrect += 1;
                }
            }
        }
    }
    
    if (routineForceEnded) {
        routineTimer.reset();} else if (crit_feedback_SimonMaxDurationReached) {
        crit_feedback_SimonClock.add(crit_feedback_SimonMaxDuration);
    } else {
        crit_feedback_SimonClock.add(1.000000);
    }
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


var finished_SimonMaxDurationReached;
var TotalCompletionTime;
var finished_SimonMaxDuration;
var finished_SimonComponents;
function finished_SimonRoutineBegin(snapshot) {
  return async function () {
    TrialHandler.fromSnapshot(snapshot); // ensure that .thisN vals are up to date
    
    //--- Prepare to start Routine 'finished_Simon' ---
    t = 0;
    frameN = -1;
    continueRoutine = true; // until we're told otherwise
    // keep track of whether this Routine was forcibly ended
    routineForceEnded = false;
    finished_SimonClock.reset();
    routineTimer.reset();
    finished_SimonMaxDurationReached = false;
    // update component parameters for each repeat
    final_score_vlaue_Simon.setText(score);
    // Run 'Begin Routine' code from save_final_data_Simon
    psychoJS.experiment.addData("Fully Congruent Correct", Fully_Congruent_Correct);
    psychoJS.experiment.addData("Fully Congruent Incorrect", Fully_Congruent_Incorrect);
    psychoJS.experiment.addData("Fully Incongruent Correct", Fully_Incongruent_Correct);
    psychoJS.experiment.addData("Fully Incongruent Incorrect", Fully_Incongruent_Incorrect);
    psychoJS.experiment.addData("StimCongruent RespIncongruent Correct", StimCongruent_RespIncongruent_Correct);
    psychoJS.experiment.addData("StimCongruent RespIncongruent Incorrect", StimCongruent_RespIncongruent_Incorrect);
    psychoJS.experiment.addData("StimIncongruent RespCongruent Correct", StimIncongruent_RespCongruent_Correct);
    psychoJS.experiment.addData("StimIncongruent RespCongruent Incorrect", StimIncongruent_RespCongruent_Incorrect);
    total_correct = (((Fully_Congruent_Correct + Fully_Incongruent_Correct) + StimCongruent_RespIncongruent_Correct) + StimIncongruent_RespCongruent_Correct);
    total_incorrect = (((Fully_Congruent_Incorrect + Fully_Incongruent_Incorrect) + StimCongruent_RespIncongruent_Incorrect) + StimIncongruent_RespCongruent_Incorrect);
    psychoJS.experiment.addData("Total Correct", total_correct);
    psychoJS.experiment.addData("Total Incorrect", total_incorrect);
    psychoJS.experiment.addData("Final Score", score);
    psychoJS.experiment.addData("PracRepeats",PracRepeats)
    CompletionTime = (runningClock.getTime() / 60);
    psychoJS.experiment.addData("Completion Time", CompletionTime);
    psychoJS.experiment.addData("Task", "Simon");
    TotalCompletionTime = (globalClock.getTime() / 60);
    psychoJS.experiment.addData("Total Completion Time", TotalCompletionTime);
    
    finished_SimonMaxDuration = 6
    // keep track of which components have finished
    finished_SimonComponents = [];
    finished_SimonComponents.push(finished_text_Simon);
    finished_SimonComponents.push(finished_text2_Simon);
    finished_SimonComponents.push(final_score_Simon);
    finished_SimonComponents.push(final_score_vlaue_Simon);
    
    finished_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent)
        thisComponent.status = PsychoJS.Status.NOT_STARTED;
       });
    return Scheduler.Event.NEXT;
  }
}


function finished_SimonRoutineEachFrame() {
  return async function () {
    //--- Loop for each frame of Routine 'finished_Simon' ---
    // get current time
    t = finished_SimonClock.getTime();
    frameN = frameN + 1;// number of completed frames (so 0 is the first frame)
    // update/draw components on each frame
    // is it time to end the Routine? (based on local clock)
    if (t > finished_SimonMaxDuration) {
        finished_SimonMaxDurationReached = true
        continueRoutine = false
    }
    
    // *finished_text_Simon* updates
    if (t >= 0.0 && finished_text_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      finished_text_Simon.tStart = t;  // (not accounting for frame time here)
      finished_text_Simon.frameNStart = frameN;  // exact frame index
      
      finished_text_Simon.setAutoDraw(true);
    }
    
    
    // if finished_text_Simon is active this frame...
    if (finished_text_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *finished_text2_Simon* updates
    if (t >= 0.0 && finished_text2_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      finished_text2_Simon.tStart = t;  // (not accounting for frame time here)
      finished_text2_Simon.frameNStart = frameN;  // exact frame index
      
      finished_text2_Simon.setAutoDraw(true);
    }
    
    
    // if finished_text2_Simon is active this frame...
    if (finished_text2_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *final_score_Simon* updates
    if (t >= 0.0 && final_score_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      final_score_Simon.tStart = t;  // (not accounting for frame time here)
      final_score_Simon.frameNStart = frameN;  // exact frame index
      
      final_score_Simon.setAutoDraw(true);
    }
    
    
    // if final_score_Simon is active this frame...
    if (final_score_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    
    // *final_score_vlaue_Simon* updates
    if (t >= 0.0 && final_score_vlaue_Simon.status === PsychoJS.Status.NOT_STARTED) {
      // keep track of start time/frame for later
      final_score_vlaue_Simon.tStart = t;  // (not accounting for frame time here)
      final_score_vlaue_Simon.frameNStart = frameN;  // exact frame index
      
      final_score_vlaue_Simon.setAutoDraw(true);
    }
    
    
    // if final_score_vlaue_Simon is active this frame...
    if (final_score_vlaue_Simon.status === PsychoJS.Status.STARTED) {
    }
    
    // check for quit (typically the Esc key)
    if (psychoJS.experiment.experimentEnded || psychoJS.eventManager.getKeys({keyList:['escape']}).length > 0) {
      return quitPsychoJS('The [Escape] key was pressed. Goodbye!', false);
    }
    
    // check if the Routine should terminate
    if (!continueRoutine) {  // a component has requested a forced-end of Routine
      routineForceEnded = true;
      return Scheduler.Event.NEXT;
    }
    
    continueRoutine = false;  // reverts to True if at least one component still running
    finished_SimonComponents.forEach( function(thisComponent) {
      if ('status' in thisComponent && thisComponent.status !== PsychoJS.Status.FINISHED) {
        continueRoutine = true;
      }
    });
    
    // refresh the screen if continuing
    if (continueRoutine) {
      return Scheduler.Event.FLIP_REPEAT;
    } else {
      return Scheduler.Event.NEXT;
    }
  };
}


function finished_SimonRoutineEnd(snapshot) {
  return async function () {
    //--- Ending Routine 'finished_Simon' ---
    finished_SimonComponents.forEach( function(thisComponent) {
      if (typeof thisComponent.setAutoDraw === 'function') {
        thisComponent.setAutoDraw(false);
      }
    });
    // the Routine "finished_Simon" was not non-slip safe, so reset the non-slip timer
    routineTimer.reset();
    
    // Routines running outside a loop should always advance the datafile row
    if (currentLoop === psychoJS.experiment) {
      psychoJS.experiment.nextEntry(snapshot);
    }
    return Scheduler.Event.NEXT;
  }
}


function importConditions(currentLoop) {
  return async function () {
    psychoJS.importAttributes(currentLoop.getCurrentTrial());
    return Scheduler.Event.NEXT;
    };
}


async function quitPsychoJS(message, isCompleted) {
  // Check for and save orphaned data
  if (psychoJS.experiment.isEntryEmpty()) {
    psychoJS.experiment.nextEntry();
  }
  // Translating...
  psychoJS.window.close();
  psychoJS.quit({message: message, isCompleted: isCompleted});
  
  return Scheduler.Event.QUIT;
}

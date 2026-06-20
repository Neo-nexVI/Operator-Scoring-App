---
hide:
    - navigation
---
## Operators and Numbers
Operators(Trainer/Trainee) generate calibration events, over the course of the project. Since the stations do not save any existing data from previous days, Opeartors have to recalibrate their station each day. 

The Event, now called a score, is captured and recorded across a series of spread sheets, as a way to keep track of and organise all scores for data visualisation. Scores are tracked each day of each week, for the foreseeable future, unless stated over wise.

??? tip "Over and Over"
    *If an Operator is constantly generating calibration events and they have not met the standard, the closest score to the standard will be taken*

## Organising the Numbers
Keeping track of scores is one thing, giving them meaning is another. A simple structure such as a name tied score works fine, however it looses any addition context to our analysis only using these two fields.

- What about the Station? Where was it done?

- What about the Date? When was it done??

- What about the Time? When exactly was it done?

Adding more unique and specific fields to the scope of our existing fields adds more meaning and significance of the data being collected. Yes! Two fields work well for small data sets, however larger more complex sets that grow over time become a daunting task to organise and manipulate.

## Why does it matter?
Logging scores is important because it provides a series of records, performance metrics, patterns and progress reports. Through these aspects we can make critical decisions that impact our future. We can form a deeper understanding analysing the scores. It also proves legitmacy on the work done by the Opeartors. If questioned, we have the evidance to support who had done the calibration, what station, what date and what time.

---
## Score System Tracker Evolution of Data Capture Systems
A name given to the spreadsheets that were taksed with recording calibration events. Multiple versions and variations of an SST(Score Sheet Tracker) have been created, each evolving to fit the needs of the project as it grew

### Version 1
The first version of the sst, was tasked with laying a basic foundation for logging and tracking scores. It must be robust enough to accommodate for critical factors, such as the all known operators, their name, the station they were assigned to and the score they obtained. This version was simple and recorded the: 

- Station
- Camera
- Operator
- Start Time
- End Time
- Total Time
- Score

It focused solely on the Trainees and was built during their training periods. It later encorporated Trainers, then switched back to Trainees only

![Version 1](images/sst_version_1.png)

#### Version 1.1
This iteration was a slight modification which made reductions to simplify the scope. Instead it recorded the:

- Name
- Station 
- Score

The start time and end time were dropped to aid in speed and efficiency when processing scores. Since majority of the Trainees were steadily familiarising themselves with the process of calibrating a station, the time field was dropped. The camera field was dropped due to the speed and frequency of the Trainee calibrations.

![Version 1.1](images/sst_version_1.1.png)

---
### Version 2
The second version of the sst presented the challenge of recording data for an evaluation test among the Trainees. Its purpose was to the record the trainees score, along with the total duration they took to obtain it, and for an added bonus, the time taken to execute a fake production run. It recorded the:

- Calibration Event:
    - Station
    - Name
    - Start Time
    - End Time
    - Total
    - Score
    - Notes
    - Rating

**AND**

- Production Run:
    - Name
    - Teamwork
    - Object Handling
    - Mechanics (Glass & Hydraulics)
    - Cropping
    - Export
    - Marrying Images

![Version 2_part1](images/sst_version_2_part1.png)

![Version 2_part2](images/sst_version_2_part2.png)

---
### Version 3
Version 3 was built from the foundations of version 2. This version was used as a test-case for the second evaluation test. This time to select temporary Junior Operators to increase the number of active hands during digitising. This version also split the sst into 4 distinct sections. It recorded the:

- Trainee info:
    - Date
    - Name
    - Previous pass

- Calibration:
    - Station
    - Start time
    - End time
    - Time difference
    - Time over
    - Score
    - Rating
    - Notes
    - Comments

- Time Loss:

- Production:
    - Start time
    - End time
    - Time diff
    - Time over
    - Object handling
    - Mechanics
    - Cropping
    - Export
    - Rating
    - Notes
    - Comments

- Totals:
    - Total time
    - Actual time
    - Overall rating
    - Analysis

After the test, all Trainees were vetted. Those who passed the required standard were temporarily phased into the Digitisation Team.

![Version 3_part1](images/sst_version_3_part1.png)

#### Version 3.1
After validating version 3, version 3.1 was a slight modification to fit the needs of the second evaluation test. This time each Trainee was placed in a pair, known as a set, two Trainees evaluated at once. This Version recorded:

- Trainee info: 
    - Name
    - Set

- Calibration:
    - Station 
    - Start Time 
    - End Time
    - Time Difference
    - Time Over 
    - Score 
    - Rating 
    - Notes 
    - Comments

- Time Loss:

- Production: 
    - Start Time
    - End Time
    - Time Diff
    - Time Over
    - Object Handling
    - Mechanics
    - Cropping
    - Export
    - Rating
    - Notes
    - Comments
    - Station 1
    - Station 2

- Totals:
    - Total Time
    - Actual time 
    - Overall Rating 
    - Analysis

Similar to the previous test. All trainees were vetted, however, those who passed the evaluation were assigned to permanent Digitisation roles, under supervision from the Trainers(Veterans), for the foreseeable future.

![Version 3.1_part1](images/sst_version_3.1_part1.png)

![Version 3.1_part2](images/sst_version_3.1_part2.png)

---
### Version 4
Version 4 is the most recent iteration of the sst, built from Version 3. Its purpose is to maintain simplicity and efficiency along with the ability to be flexible and modular and to track the newly assigned Trainees. It was designed to record multiple scores instead of singular scores. It is split into two sections

- Trainee Info: 
    - Name 
    - Station 
    - Time 
    - Present 
    - Prior Pass

- Results:
    - Score 
    - Comments 
    - Previous Score(s)

![Version 4](images/sst_version_4.png)

#### Version 4.1
This version , an evolution of version 4, included Trainers into the mix and recorded their calibration events. It recorded:

- Trainee info: 
    - Name
    - Station
    - Time
    - Present
    - Prior Pass
    - Trainer

- Results:
    - Score 
    - Comments 
    - Previous Score(s)

![Version 4.1](images/sst_version_4.1.png)

#### Version 4.1.1
This temporary iteration was used to log a perfect work day. It took into consideration two highly specialised fields, the avaerage sized book and a calibration percentage of 80% or higher, 17% below the usual standard. This test was ran over 2 days. This time the sst is split into three sections:

- Trainee Info: 
    - Name 
    - Station
    - Time
    - Present
    - Prior Pass
    - Trainer

- Results:
    - Start Time,
    - End Time, 
    - Tot Time
    - Score

- Book: (Iterated increment. eg. Book1, Book1, Book3, etc) 
    - Start
    - End 
    - Tot 
    - Images

![Version 4.1.1](images/sst_version_4.1.1.png)

#### Version 4.1.2
Updated to match the new schedule system. Added a "lunch" option to the dropdown menus, as well as a "NULL" option, to fine tune tracking. *Only lasted 2 days and was scrppaed afterwards.*

- Trainee Info: 
    - Name 
    - Station
    - Time
    - Present
    - Prior Pass
    - Trainer

- Results:
    - Start Time
    - End Time
    - Tot Time
    - Score

- Book: (Iterated. eg. Book1, Book1, Book3, ..., etc) 
    - Start
    - End 
    - Tot 
    - Images

---
### Version 5
This Temporary version , split across multiple sheets, was built from a combintaion of version 2 and version 4 and  was used to log how fast a calibration can be in a perfect world. This test was ran over 2 days and was used as a justification for more golden thread targets, removing the issue of Operators needing to share targets. The new gimick for this verison was that of *lag time*. 

!!! tip "Lag Time" 
    the time elapsed from final export, golden thread process and finally obtaining score.

It tracked the:

- Station 
- camera
- Start Time
- Stop Time
- Elapsed Time
- Lag Time
- Operator

![Version 5_part1](images/sst_version_5_part1.png)

![Version 5_part2](images/sst_version_5_part2.png)

![Version 5_part3](images/sst_version_5_part3.png)

---
### Version 6
Version 6 follows the same principles established by version 4, infact version 6 is an extension of version 4. The idea around this version was to focus solely on evaluating the Junior Operators (Trainees chosen to continue) as a final test to graduate to the Digitisation Team as permenant trusted Operators. 

Version 6 expanded on the existing standardised data entry strucutes and made use of a google form, given to the Trainers to enter data on the Trainees, which is then printed in a google spreadsheet. The idea was to use the structure of version 4 with the evaluationes done using version 3's fields, bascially combining both as one.

!!! warning "Important"
    **This Version has been permenantly retired and will see no further updates. Due to unforseen circumstances the evalutaion was canceled**

---
### Version 7
Version 7 is a functional web app, built on all the best practices and principles from previous versions. Its primary goal is to eliminate the clunky mess of sifting throguh spreadsheets to capture and organise data, as well as creating a quick, easy and simple platform to enter and review data.

![Version 7](images/sst_version_7_part1.png)

![Version 7](images/sst_version_7_part2.png)

#### It Works but its clunky
Version 7 was built with a combination of software packages. FastAPI and Dash, Plotly Dash, where used to build a working model of the the DST app. FastAPI served HTML pages while DASH craeted visualistion dashboards. The two were connected via a CSV file acting as a mjerry-rigged-database. 

A user enters data on the FastAPI side, which writes data to the CSV file, Dash then looks at the CSV file and updates the graph it is displaying. 

#### The Painpoints
The "App" worked, however, a few key pain points would occur over time. Since the "database" was a flat file, it has no security, ad hoc queries can not be done, and data the data would not be protected by ATOMIC laws. Also Dash will constantly refresh the page after 10 seconds to constantly check for updates to the system.

??? note "Development"
    During development, the idea and use of cronjobs were implemented. The idea was a work around to data integrity. The user would write to the main file however, if at anypoint that file was missing, corrupted or cannot be accessed, a temporary(temp) file will be craeted in its place and act as the file the user is writting to. During all of this a third file exists and will be written to by both the main file and temp file acting as a "hard" backup. At the end of the day, the temp file will be deleted, making use of the cronjob, to keep data clean.

!!! warning "Important"
    *After this update, the development of Version 7 was stopped, making way for Version 7.1*

### [version7.1](quickstart.md)
Version 7.1 is a more refined Version of version 7 built with a database to properly manage data, keep integrity and add some form of scalability. This version is the successor to version 4.1 and the reimagining of verison 6 built from the foundation of version 7.

[Learn more about it here](overview.md)

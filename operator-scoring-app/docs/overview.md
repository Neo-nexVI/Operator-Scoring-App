---
hide:
    - navigation
---
## What is OSA?
The **`Operator Scoring App (OSA)`** App is a tool designed to help the current and future members of Quality Assurance (QA) Team, to capture and record calibraiton events in the Digitisation Department.

The app was designed to capture the most basic details of a calibration event/record with minimal issues. Built to increase efficiency, maintian ingetrity, add security and introduce scalability. The app was also built to remove the need for spreadsheets and paper records, which can either be lost, damaged destroyed and or manipulated. It also removes the need for third parry software removing any potential for outside breaches. 

## The Issue
Once the Operators, digitisation technicians, are ready with their catalyst, *an image of a professional photography target*, they hand it over to a memeber of the QA team. They then perform the analaysis of the catalyst and generate a score based on the inputs from the Operator, concluding a calibraiton event.

As you would expect, this event would be written down on paper(perferably sticknote) or recorded in a spreadsheet. This works in practice but falls apart when multiple strctures are created to capture the fields of the record. There is only a single method to capture a calibration event but multiple fields of information that can be derived from a calibration event. 

>*In Other wrods, during the early days of the project, capturing calibration evnets were not standaradised*

### Pre App Issues
Before the App, The QA Team had records across multiple spreadsheets and or on paper(stickynotes). Majority of calibration events were initially tied to a single spreadsheet but as the projcet evvolved, a single sheet could not fill the needs alone. These updates and changes birthed the idea of the [Score System Tracker (SST)](DataGathering.md), a plan to standarised and moduelise a single spreadsheet to fit the needs of the growing projects. Theses processes and sheets were strong and captured critical details, however they presented a few key issues.

- Data drift: some records are lost or were not recorded
- Internet Access: spreadsheet may only be accessible online
- Incorrect Datatypes: makes batch processing more difficult
- Performance Issues: large data sets slow down processing
- Security Concerns: spreadsheets are not fully secure
- Multiple Spreadsheets: data is shared across more than one sheet
- Multiple Spreadsheet Structures: differnet sheets capture diffferent data

## The Solution
The solution was simple, not just standardise the sheets, but to build an app to standarise the entire process, making data entry easier. The app seeks to solve the majority of these problems by streamlining the existing process and adding integrity to the data. Here the data is structured and kept intact via a database, ensuring that no major errors, issues or corruption can occur with data entry. 

>*The data has to be correct else it can not be entered into the system*

The new system provides:
- Data Structures: you can only enter this data type or nothing happens
- Accessibility and Privacy: app can only be accessed by those who hav access to it
- Scalability: can increase the size and score of the data
- Query Power: perform adhoc queriesa nd analysis that handle large datasets
- Automation and Integration: easily connect to third party apps, tools and services

## What is a Calibraiton Event
A calibration event is the term given to the process of generating a calibration before any digitisation procedure can be done. It is done each day by the Operators. 

The Operators will begin their daily ruotine and input the correct settings and take a picture of an image of a professional target, the catalyst. This is the bread and butter of the digitisation procees, without it, the entire production process would fall apart. 

Now that the Operator has compeleted their set and genreated their catalyst, it is handed over to the QA team for analysis. Here The QA team uses specialised software to analyse the catalyst and return a result, called a score, to the operator. 

!!! tip "Thresholds"
    Operators need to achieve a score equal to or higher than 96.5%. They is one condition where an Operator can bypass this standard, however it is only used if all efforts to achieve 96.5% or more are exhausted. Following that the attempt that is as close to 96.5 is taken.

## The Core Fields
Over the course of the project, they are 4 key fields of a calibration event, these fields have been identified as the 4 key fields that capture an event as quick as possible with as little effort and provide the most informatoin doing so.

| Field       | Purpose                                             |
| ----------- | --------------------------------------------------- |
| Operator    | the name of the operator who took part in the event |
| Station     | the station the event was generated |
| Date & Time | the date and time the event was recorded            |
| Score       | the result, calibration/score, of the event         | 
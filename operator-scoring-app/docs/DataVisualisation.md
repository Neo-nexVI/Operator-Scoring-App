---
hide:
    - navigation
---
## The Story Behind the Numbers
Each Score of every Operator has a story to tell. To many they are a dizzying combination of numbers 0-9, but With a bit of structure, organisation and carefully crafted formulas, we can transform those numbers into stunning visual graphs, to reveal their true meaning.

## Graphing the Results
To generate these graphs we use a high level programming language called python, perfect for manipulating data just like this. They are a number of additional bits and pieces you can add ontop of python for more functionality called, packages. For our data manipultaion we mainly use two packages. `Pandas` and `Plotly`.

- Pandas allows us to process our data similar to a spreadsheet, allowing us to access the rows and columns we wish to examine.

- Plotly is our next package, used for data visualisation. It can produce pie charts, bar charts, scatter plots, histograms, box plots, etc. Below are examples of those graphs being constructed to aid in the visualisation of all Operators scores

### Type of Graphs
Through the use of specialised graphs: linear, distribution and violin, we can visualise some of the deeper meaning behind the scores. We can see if an Operator is performing as expected, accessing or falling behind. We could even predict their range of future scores.

- **Linear or line**: shows the relationships between two or more points in the data set using a straight line. It also shows the rate of change between those points. (used for dates and individual graphs)

- **Distribution**: shows the frequency of different values in the data set. It shows how different values or outcomes occur. A histogram is used to isolate individual scores

- **Violin**: shows the distribution of data across groups in the data set. The width of the curve(bulge) is tied to the frequency of data points in each region.
Below are 4 graphs that show the visualisation of Digitisation Technician data.

---
### The 4 Core Graphs
Theese graph shows all the scores that have been captured by all Trainers and Trainees of the project on every calibration.

![violin](data_vis_images/violin_1.png)
Violin Graph

All Operators are shown along with their all their recorded scores. The idea is that all operators are shown and compared with each other. It shows where all scores are on a given line on an individual basis.

![iso_operator](data_vis_images/violin_2.png)
Isolating a single operator in the graph

![comparing_operator](data_vis_images/violin_3.png)
Comparing Operators in the graph

---
The Histogram shows all scores similar to the violin, however it shows the distribution, where do all the scores lie on a number line from 0 to 100. The area/region we only want to focus on is the right side, showing the distribution for 95% - 100%. This shows that the majority of operators are equaling or surpassing 97%, and if not on the close to it.

![distribution](data_vis_images/distro_1.png)
Distribution Graph

---
This graph shows the total duration of the process of recording all scores. It takes and reads the dates stored in the dates field. It can also display the average score, maximum score and minimum score.

![dates](data_vis_images/dates_1.png)
Dates Graph

---
If you want to get personal. You can use the individual graph to display only a single operator. It shows the operators scores, the date and station it was generated at.

![individual](data_vis_images/indi_1.png)
Individual/Personal Graph

## [How did we get all this?](DataGathering.md)

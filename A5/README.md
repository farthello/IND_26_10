# A5 - Project Reflection

**Course:** DTU 41934 Advanced BIM  
**Group:** 10  
**Focus area:** Indoor - windows and natural light

## Summary

Throughout A1-A5, we have worked with the extraction and analysis of IFC data, with a specific focus on daylight assessment and its application in building design. Our project developed from investigating floor-area quantities to defining a daylight-related use case, developing a tutorial and implementing an automated screening tool, with the intention of avoiding overlap with tools previously developed for this course.

*We had initially considered developing a tool for calculating the window-to-floor-area ratio. However, we discovered that a similar tool had already been developed in a previous course run, and as such, we ended up having to rethink our use case and consider how we could differentiate our tool from the existing ones.*

In [A1 - Forensic BIM](../README.md), we were introduced to the extraction and interpretation of information from IFC models. Here, we specifically worked with floor-area quantities, which later became relevant to our daylight assessment.

In [A2 - Use Case](../A2/README.md), we defined the purpose of our tool based on the BR18 10% method for daylight assessment. Through the development of our BPMN diagram and the definition of our information requirements, we identified what information was needed from the IFC model, how it should be processed and what we wanted to obtain from the tool.

For [A3 - Teach](../A3/README.md), we further explored the use of the IfcOpenShell package through Python. In developing our tutorial, we worked with the identification of IFC entities, their properties and quantities, as well as the extraction and export of this information. These were functionalities that we would later need in the development of our own tool.

In [A4 - Tool](../A4), we applied some of the functionalities explored in A3 to our use case, specifically through the extraction of room and window areas. An additional aspect we had to consider was how to associate the individual windows with their corresponding rooms, as extracting the quantities alone was not sufficient for carrying out the daylight assessment.

In [A5 - Reflection](../A5/README.md) , we reflect on the development of our tool, the feedback received on our tutorial and our individual learning experiences throughout these assignments.

## Your learning experience for the concept you focused on


### Rasmus

- **Identify your own level at the beginning of this course and where you ended.**
  
**(A)** Before this course, I had completed 41927 (OpenBIM), so I was already familiar with IFC data. However, that course focused mainly on modelling and ensuring that the exported IFC data was correct, rather than analysing the data itself. I also had experience working with data analysis, primarily through Excel and my work, as well as several smaller Python projects. What was new to me was developing a tool collaboratively using GitHub and working directly with IFC data through Python. Throughout the course, I have therefore moved from primarily understanding IFC modelling to being able to extract and analyse the data for specific purposes.   

- **What else do you still need to learn?**
  
**(A)** I still need to improve my programming skills, particularly when it comes to structuring larger projects and writing maintainable code. I would also like to become better at developing tools that are more general and not limited to a single use case or IFC model, as this was one of the challenges we encountered during the course.

- **How might you use OpenBIM in the future?**
  
**(A)** My main interest in my studies is increasingly focused on Machine Learning, and I would like to explore how this could be combined with OpenBIM. For example, IFC models contain large amounts of structured building data that could be used to train models, identify patterns or investigate relationships between building characteristics that might not otherwise be obvious.

### Elin

- **Identify your own level at the beginning of this course and where you ended.**

My experience with OpenBIM prior to this course was mostly in terms of exchanging building models between different software, like Bonsai, Grasshopper and Revit, where the extent of information I could utilise was determined by the software I was working in, so probably the level of a modeller, according to the given figure. 
I believe i have throughout this course gained some of the competencies of an analyst, though I would not necessarily consider myself to be fully at that level yet.

- **What else do you still need to learn?**
  
I would probably need to learn the more of the extends and limitiations of IFC data, as I only had to oppertunity to work with it through an indoor themed perspective, as it was the focus of our group. I could see other aspects of building design being more difficult to tackle with IFC data only, as much of what we have worked with throughout the course has revolved around extracting information that is already available to us, but what if the information we need isn't there to begin with?

- **How might you use OpenBIM in the future?**

If i had to define it specifically, I think i could use it to further develop tools incorporating IFC data, with a more specific focus on promoting the reuse of concrete elements, as that is what i have experince researching. In my bachelor's thesis, we worked with NDT methods for assessing the reusability of existing concrete elements, which involved quite a substantial amount of documentation and interpretation of the results. It could be interesting to look into how the information obtained through these investigations could be incorporated into an IFC model, and whether parts of the assessment could then be carried out based on the guidelines and standards developed by Danish Standard.

### Joachim

- **Identify your own level at the beginning of this course and where you ended.**
  
**(A)** At the beginning of the course, I would primarily have categorised myself as a Modeller, given my previous experience with Revit and Bonsai. Throughout the course, I have progressed towards becoming an Analyst, with a better understanding of how to extract, process and utilise IFC data for specific engineering problems.

- **What else do you still need to learn?**
  
**(A)** I would like to further develop my understanding of the IFC data structure and improve my Python programming skills, particularly in relation to developing more robust and adaptable tools that can handle more IFC models than the ones we used.

- **How might you use OpenBIM in the future?**
  
**(A)** I can see myself using OpenBIM to develop customised engineering tools in situations where existing software does not provide the desired functionality and output. This could involve automating calculations, extracting and processing model data or performing specific design and compliance checks.


## Your process of developing the tutorial


### Did the process of the course enable you to answer or define questions that you might need later for your thesis?

**Rasmus:**
**(A)** I have not yet decided on a topic for my master's thesis, but I can see OpenBIM being relevant depending on the project. One thing I am particularly confident I will use is BPMN diagrams. Defining the flow of information helped me identify gaps and missing steps in our tool, and I think this approach could be equally useful when planning more complex workflows in future projects.

**Elin:**
Not necessarily any specific questions for my master's thesis, as I have yet to decide on a topic, but it has given me some ideas in terms of how I could go about answering them. Especially when looking back at previous projects, where much of the time was spent manually collecting and processing data, I can see how some of the methods introduced throughout this course could've been beneficial.

**Joachim:**
**(A)** Although I have not yet decided on a topic for my master's thesis, I believe the process of defining a use case in A2, identifying the necessary information and translating this into a functional tool could be valuable. These concepts are applicable beyond OpenBIM and could help me establish a structured workflow in order to define the questions i want to be answering in my thesis.

### Would you have preferred to have been given less choice in the use cases?

**Rasmus:**
**(A)** No, I think the freedom to choose our own use case was valuable. Initially, it was difficult to find a good idea and decide which direction to take the tool. However, the freedom also allowed us to be more creative and explore our personal interests, which made the development process more interesting and gave us more ownership of the final result.

**Elin:**
No, i quite liked the freedom we were given in terms of defining our own use case. I did, however, find the structure of the course somewhat confusing at times, especially in the beginning when i didn't quite understand what we were working towards. Though in its own way it worked, as we gradually gained an understanding of the purpose of the different assignments through doing them.

**Joachim:**
**(A)** Initially, I was apprehensive about the amount of freedom we were given and would have preferred a more clearly defined direction, as that is what I was used to in other courses. However, as the course progressed, I began to appreciate the flexibility of defining our own use case and exploring an area of personal interest.

### Was the number of tools for the course appropriate? Which ones would you leave out?


**Rasmus:**
**(A)** I think it is appropriate to develop multiple versions of a tool throughout the course. However, particularly in A4, several changes were introduced because of changes in the expected format and outputs from the course staff. It would have been helpful if these requirements had been established earlier, as we had already developed a complete version of our tool before having to make these adjustments.

**Elin:**
As we considered four tools or tool concepts in total, including two versions of our tool in A4 and the daylight-related tool concept in A2, where we experimented with the different results we wanted to obtain from our tool. One tool was considered for the first assignment, A1, where we defined a specific problem regarding the interpretation of floor area. This contributed to a draft tool with the purpose of addressing that issue, however later discarded, as the focus of our group was changed. Although this initial tool could potentially be left out in future course runs, it introduced us to some of the challenges associated with extracting and interpreting IFC quantities, which were also relevant to our daylight tool.


**Joachim:**
**(A)** I think the number of tools introduced throughout the course was appropriate, and I would not necessarily leave any of them out. However, I would have appreciated slightly more guidance and practical examples at the beginning of the course to gain a better understanding of how to utilise the tools before working with them independently.




## Summary of the feedback you received on your tutorial

### Did the tool address the use case you identified?

The tutorial developed in assignment [A3](../A3/README.md) regarded the use of the IfcOpenShell package, which is available through the Python language.

According to the received feedback on our tutorial, our topic was considered quite relevant for future beginners to OpenBIM working with IFC elements, as the tutorial gave a guide to installing the IfcOpenShell package and described some of its core properties, use of functions and extraction of IFC data.

The functionalities described in the tutorial were further utilised in the development of our tool in A4, where the extraction of IFC data was used for the purpose of daylight assessment.

Considering the use case we identified in [A2](../A2/README.md), the developed tool addresses the initial intention of assessing daylight conditions based on the relationship between window area and floor area. However, the further intention of providing support for window sizing was not fully addressed, as the tool does not calculate the additional glazing area needed or consider different window-sizing scenarios.

Furthermore, the tool does not account for corrections to the glazing area as described in the BR18 10% method. It therefore serves as an initial screening tool rather than a full verification of the daylight requirements.


### What stage does the tool you created work in Advanced Building Design?

The tool is primarily applicable in stages B and C, as described in [A4_A](../A4_A/README.md).

In stage B (Design and analyse options), the tool can be used to assess different design solutions based on their window-to-floor-area ratios.

In stage C (Integrate building systems), the tool can be used to reassess daylight conditions following changes to window dimensions and room layouts.

The tool could also be utilised in stage A for the initial screening of an existing building and in stage D for documenting the screening results and identifying unresolved daylight issues.


## (Individual) Your future for Advanced use of OpenBIM

### Are you likely to use OpenBIM tools in your thesis?

**Rasmus:**

For my master's thesis, I would like to work with Machine Learning within the building industry, and I can see OpenBIM being relevant to such a project. Machine Learning depends heavily on the availability and quality of data, and OpenBIM tools could help extract and structure large amounts of building information. However, as we experienced during this course, the quality and consistency of IFC data would still need to be evaluated before using it for further analysis.

**Elin:**

I am not sure yet, as I have not decided on a topic for my master's thesis, but it is definitely a possibility. If I were to continue working with the reuse of concrete elements, as I did in my bachelor's thesis, it could be interesting to explore how OpenBIM could contribute to the further development of some of the assessment methods we worked with.

**Joachim:**

Maybe, although this will largely depend on whether my thesis is centred around a design or case based project rather than an experimental investigation, as was the case with my bachelor's thesis. I particularly like the idea of developing a tool from the ground up, where its functionality can be tailored to a specific use case rather than being limited to the predefined functionalities of existing software. Therefore, if I decide to pursue a design or case based thesis involving IFC models, I will most likely explore the possibilities of incorporating OpenBIM tools into my workflow. Even if my thesis does not directly involve BIM, I believe the core principles taught in A2 regarding defining a use case, identifying information requirements and establishing a structured workflow are transferable to other areas. These principles could be used when developing custom tools for purposes such as data extraction, processing, experimental analysis or automating repetitive tasks for my future thesis.

### Are you likely to use OpenBIM tools in your professional life in the next 10 years?

**Rasmus:**

Currently, I do not use OpenBIM at my workplace, and I do not expect it to become particularly relevant in my current position. However, if I were to change jobs, a company working with OpenBIM, data analysis and automated engineering tools would be highly attractive to me. I can see myself working with these technologies in the future, particularly if they involve combining building engineering with programming.

**Elin:**

It is difficult to say at this point, but I could see myself using OpenBIM in my professional life. In particular, I think it could be interesting to explore how IFC data could be used to address some of the challenges related to the reuse of concrete elements that I encountered during my bachelor's thesis, incorperating the standard requerements and guides developed already, etc. by Danish Standard, and developing them for calulative usage..

**Joachim:**

Potentially, although, much like my answer regarding my thesis, this will depend on the nature of the projects and tasks I encounter in my professional career. If existing software does not provide the desired output or functionality, I can see the value in using OpenBIM tools. Their flexibility allows for the development or adaptation of tools tailored to specific tasks, enabling me to extract and process the information necessary to address a given engineering problem.

## (Individual) Wrap up

### Conclude your journey through A1-A5

**Rasmus:**

Throughout A1–A5, I have gained a much better understanding of how OpenBIM can be used beyond modelling buildings. Before this course, I was familiar with IFC data, but I had not worked much with extracting and analysing it through Python. Developing our daylight screening tool gave me practical experience with this, as well as working collaboratively on a larger programming project using GitHub.

One of the main challenges was developing a tool that could work with the available IFC data while also meeting the changing requirements throughout the course. I also found the process of defining our use case and developing BPMN diagrams useful, as it helped us understand the flow of information and identify missing steps before implementing the functions.

My biggest takeaway has been seeing how OpenBIM can be combined with programming and data analysis to develop tools for specific engineering problems. This has also made me more interested in exploring how IFC data could be used in Machine Learning, which is an area I would like to focus more on in my future studies.

**Elin:**

I found the structure of the course somewhat confusing, especially in the beginning, as I didn't quite see the correlation between what we were doing in the individual assignments and what we were supposed to end up with. However, now looking back at A1–A5, I think the structure worked in its own way, as we did end up with a working tool. Extra input to this is that I also quite appreciated the extent of material available on the course website, as it allowed us to explore things of interest on our own throughout the course, which ended up benifitting my learning.

A quite interesting aspect of this course was learning about the possibilities of utilising the IFC data for purposes other than what the model was initially created for, and applying it on earlier experince, where the IFC data could've been a plus to have, as the data is always the same standard (for each IFC version, of course).

I also found the concept of BPMN quite interesting, and the method of visuialising the code in itself made the understanding of what i was working with way faster, and this was not just for OpenBIM, but a concept as a means of visualising and developing methodologies in general.

Though i believe my understanding of OpenBIM can still be improved, working with the actual program-constructing code behind the large modelling softwares, made me way more aware of how the softwares work, and how I can utilize this understanding for my own future developments/learnings throughout my studies.

**Joachim:**

My journey through A1–A5 was both challenging and rewarding, although it took a different direction than initially anticipated when my original group disbanded three weeks into the course, resulting in a change of focus from structural column analysis to daylight screening. Having previously worked with Revit and Bonsai, I already had an interest in BIM, but my experience was primarily centred around modelling. Despite finding the course somewhat vague and challenging at the beginning, particularly due to my limited experience with GitHub and Python programming at this level, I found the progression from defining a use case to developing a functional tool very satisfying.

My biggest takeaway from this course has been discovering the flexibility of extracting, manipulating and utilising IFC data to develop customised engineering tools, rather than being limited to the predefined functionalities of existing software. This interest was further reinforced through a parallel project in the Building Fire Safety course, where we developed a parametric Excel based tool to analyse evacuation system designs, a workflow that could potentially be integrated with IFC models. Overall, this course has expanded my perspective beyond that of a modeller and towards that of an analyst, and has motivated me to explore the possibilities of OpenBIM further in my future studies and professional career.


## References

- [41934 Advanced BIM - A5: Reflect](https://timmcginley.github.io/41934/Assignments/A5.html)
- [BR18 - Daylight requirements](https://www.bygningsreglementet.dk/tekniske-bestemmelser/18/krav/379_381/)
- [IfcOpenShell documentation](https://docs.ifcopenshell.org/)

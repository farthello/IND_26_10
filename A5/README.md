      
Your delivery should tie together A3-A5 - And from a users/readers point of view we like to see dedicated references to each of the assignements' outcomes.
Therefore you may want to edit (commit changes to) the README.md in the main path of your project account to point at A3-A5 (A1-A2 is optional), or write a small intro to the Project Reflection and wrap-up that clearly links to each of the sub deliveries in those assignments. 
# A4 - IFC daylight screening

**Course:** DTU 41934 Advanced BIM  
**Group:** 10  
**Focus area:** Indoor - windows and natural light
## Summary

Throughout A1-A5, we have worked with the extraction and analysis of IFC data, with a specific focus on daylight assessment and its application in building design.

The project developed from investigating floor-area quantities to defining a daylight-related use case, developing a tutorial and implementing an automated screening tool.

## Your learning experience for the concept you focused on.

- Identify your own level at the beginning of this course and where you ended 


- What else do you still need to learn? 


- how you might use OpenBIM in the future?
To further develop programs with incorporated tools that recive ifc data with more specific focus on further promoting the reuse elements of construction materials and purpose use.


## Your process of developing the tutorial
The tool we first considered developing was a window to floor area calculation, checking if the requirements for window to floor was 

- Did the process of the course enable you to answer or define questions that you might need later for thesis?


- Would you have preferred to have been given less choice in the use cases?


## Your learning experience for the concept you focused on

- Identify your own level at the beginning of this
  course and where you ended.
- What else do you still need to learn?
- How might you use OpenBIM in the future?

### Rasmus

<!-- Individual reflection:
- Initial and final learning level.
- Development of technical skills.
- Areas for further learning.
- Potential future applications.
-->

### Elin

<!-- Individual reflection:
- Initial and final learning level.
- Development of technical skills.
- Areas for further learning.
- Potential future applications.
-->

### Joachim

- **Identify your own level at the beginning of this course and where you ended.**
  
**(A)** At the beginning of the course, I would primarily have categorised myself as a Modeller, given my previous experience with Revit and Bonsai. Throughout the course, I have progressed towards becoming an Analyst, with a better understanding of how to extract, process and utilise IFC data for specific engineering problems.

- **What else do you still need to learn?**
  
**(A)** I would like to further develop my understanding of the IFC data structure and improve my Python programming skills, particularly in relation to developing more robust and adaptable tools that can handle more IFC models than the ones we used.

- **How might you use OpenBIM in the future?**
  
**(A)** I can see myself using OpenBIM to develop customised engineering tools in situations where existing software does not provide the desired functionality and output. This could involve automating calculations, extracting and processing model data or performing specific design and compliance checks.

<!-- Previously written reflection:

To further develop programs incorporating tools
that receive IFC data, with a specific focus on
promoting the reuse and repurposing of construction
materials and building elements.
-->

## Your process of developing the tutorial

### Did the process of the course enable you to answer or define questions that you might need later for your thesis?

**Rasmus:**

**Elin:**

**Joachim:**
**(A)** Although I have not yet decided on a topic for my master's thesis, I believe the process of defining a use case in A2, identifying the necessary information and translating this into a functional tool could be valuable. These concepts are applicable beyond OpenBIM and could help me establish a structured workflow in order to define the questions i want to be answering in my thesis.

### Would you have preferred to have been given less choice in the use cases?

**Rasmus:**

**Elin:**

**Joachim:**
**(A)** Initially, I was apprehensive about the amount of freedom we were given and would have preferred a more clearly defined direction, as that is what I was used to in other courses. However, as the course progressed, I began to appreciate the flexibility of defining our own use case and exploring an area of personal interest.

### Was the number of tools for the course appropriate? Which ones would you leave out?
Tror de mener tools ift til ting vi brugte til at løse opgaverne, så github, python IFCopenshell osv..


We considered four tools or tool concepts in total, including two versions of our tool in A4 and the daylight-related tool concept in A2, where we experimented with the different results we wanted to obtain from our tool.

One tool was considered for the first assignment, A1, where we defined a specific problem regarding the interpretation of floor area. This contributed to a draft tool with the purpose of addressing that issue, however later discarded, as the focus of our group was changed.

Although this initial tool could potentially be left out in future course runs, it introduced us to some of the challenges associated with extracting and interpreting IFC quantities, which were also relevant to our daylight tool.

**Rasmus:**

**Elin:**

**Joachim:**
**(A)** I think the number of tools introduced throughout the course was appropriate, and I would not necessarily leave any of them out. However, I would have appreciated slightly more guidance and practical examples at the beginning of the course to gain a better understanding of how to utilise the tools before working with them independently.




## (As a group) Summary of the feedback you received on your tutorial

- Did the tool address the use case you identified?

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

<!-- Potential thesis topics and applications
of OpenBIM and automated IFC data analysis. -->

**Elin:**

I am not sure yet, as I have not decided on a topic for my master's thesis, but it is definitely a possibility. If I were to continue working with the reuse of concrete elements, as I did in my bachelor's thesis, it could be interesting to explore how OpenBIM could contribute to the further development of some of the assessment methods we worked with.

**Joachim:**

Maybe, although this will largely depend on whether my thesis is centred around a design or case based project rather than an experimental investigation, as was the case with my bachelor's thesis. I particularly like the idea of developing a tool from the ground up, where its functionality can be tailored to a specific use case rather than being limited to the predefined functionalities of existing software. Therefore, if I decide to pursue a design or case based thesis involving IFC models, I will most likely explore the possibilities of incorporating OpenBIM tools into my workflow. Even if my thesis does not directly involve BIM, I believe the core principles taught in A2 regarding defining a use case, identifying information requirements and establishing a structured workflow are transferable to other areas. These principles could be used when developing custom tools for purposes such as data extraction, processing, experimental analysis or automating repetitive tasks for my future thesis.

### Are you likely to use OpenBIM tools in your professional life in the next 10 years?

**Rasmus:**

<!-- Relevance to future professional interests
and engineering tasks. -->

**Elin:**

It is difficult to say at this point, but I could see myself using OpenBIM in my professional life. In particular, I think it could be interesting to explore how IFC data could be used to address some of the challenges related to the reuse of concrete elements that we encountered during our bachelor's thesis, incorperating the standard requerements and guides developed already, etc. by Danish Standard, and developing them for calulative usage..

**Joachim:**

Potentially, although, much like my answer regarding my thesis, this will depend on the nature of the projects and tasks I encounter in my professional career. If existing software does not provide the desired output or functionality, I can see the value in using OpenBIM tools. Their flexibility allows for the development or adaptation of tools tailored to specific tasks, enabling me to extract and process the information necessary to address a given engineering problem.

## (Individual) Wrap up

### Conclude your journey through A1-A5

**Rasmus:**

<!--
- Overall learning experience throughout A1-A5.
- Main challenges and learning outcomes.
- Development of your understanding of OpenBIM.
-->

**Elin:**

<!--
- Overall learning experience throughout A1-A5.
- BPMN and workflow mapping.
- Information exchange between tools and disciplines.
- Main challenges and learning outcomes.
-->

**Joachim:**

My journey through A1–A5 was both challenging and rewarding, and it took a slightly different direction than I had initially anticipated. Three weeks into the course, my original group disbanded, meaning I had to change my focus from structural column analysis to daylight screening. Having previously taken two BIM courses involving Revit and Bonsai (formerly BlenderBIM), I already had an interest in BIM and an understanding of modelling and information extraction through quantity take-offs. However, this course introduced me to a completely different way of working with BIM, where the model becomes a source of information that can be used to develop custom tools for analysing and checking specific design criteria that one can define independently. Although I found the course somewhat vague and challenging at the beginning, particularly due to my limited experience with GitHub and Python programming at this level, the progression from identifying a problem and defining a use case to developing a functional tool and communicating its purpose to others was very satisfying.

What I particularly enjoyed throughout this course was discovering the possibilities of developing tools that automate otherwise repetitive engineering tasks. Interestingly, in parallel with this course, I was working on a fire safety project in the Building Fire Safety course, where we ended up developing a parametric Excel-based tool to analyse evacuation system designs and calculate evacuation times based on geometric inputs. This further reinforced my interest in developing customised engineering tools and made me realise how these workflows could potentially be integrated with IFC models. I have always enjoyed the flexibility of BIM, both in terms of modelling and assigning information, but this course has expanded my perspective beyond that of a modeller and towards that of an analyst.

Looking back at my journey through A1–A5, I feel that one of my biggest takeaways has been discovering the flexibility and potential of being able to directly extract, manipulate and utilise data from IFC models. What I find particularly fascinating is that, rather than being limited to the predefined functionalities of existing software, you have the freedom to define your own criteria, determine what information is relevant and develop tools tailored to your specific needs. Whether the purpose is to automate time-consuming calculations, perform design checks or investigate entirely different aspects of a building, the underlying workflow can be adapted to a wide range of engineering disciplines. This has motivated me to explore the possibilities of OpenBIM further and potentially develop similar tools in my future studies and or professional career.


## References

- [41934 Advanced BIM - A5: Reflect](https://timmcginley.github.io/41934/Assignments/A5.html)
- [BR18 - Daylight requirements](https://www.bygningsreglementet.dk/tekniske-bestemmelser/18/krav/379_381/)
- [IfcOpenShell documentation](https://docs.ifcopenshell.org/)

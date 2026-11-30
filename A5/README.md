      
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
- Did the process of the course enable you to answer or define questions that you might need later for thesis?


- Would you have preferred to have been given less choice in the use cases?


### Tools considered throughout the course

We considered four tools or tool concepts in total, including two versions of our tool in A4 and the daylight-related tool concept in A2, where we experimented with the different results we wanted to obtain from our tool.

One tool was considered for the first assignment, A1, where we defined a specific problem regarding the interpretation of floor area. This contributed to a draft tool with the purpose of addressing that issue, however later discarded, as the focus of our group was changed.

Although this initial tool could potentially be left out in future course runs, it introduced us to some of the challenges associated with extracting and interpreting IFC quantities, which were also relevant to our daylight tool.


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
- are you likely to use OpenBIM tools in your thesis?
- are you likely to use OpenBIM tools in your professsional life in the next 10 years?
Rasmus
Elin
Joachim

## (Individual) Wrap up
- conclude the journey through A1-A5
Rasmus
Elin: bpmn
Joachim


## References

- [41934 Advanced BIM - A5: Reflect](https://timmcginley.github.io/41934/Assignments/A5.html)
- [BR18 - Daylight requirements](https://www.bygningsreglementet.dk/tekniske-bestemmelser/18/krav/379_381/)
- [IfcOpenShell documentation](https://docs.ifcopenshell.org/)
# IMPORTS
import matplotlib.pyplot as plt
import numpy as np
import random

# How many students took each GCSE, from 2021 to 2025
physics_uptake = [164330, 166550, 172725, 174735, 162865]
chemistry_uptake = [165710, 167190, 173530, 174745, 163100]
biology_uptake = [171835, 174605, 180125, 183360, 171690]
compsci_uptake = [77245, 79135, 88530, 93980, 89610]
geog_uptake = [268180, 279205, 283020, 287600, 291880]
history_uptake = [278880, 278750, 298155, 312410, 293835]
french_uptake = [125655, 126185, 126560, 130650, 128155]
spanish_uptake = [109655, 116355, 121670, 129935, 131985]
combined_uptake = [840955, 854450, 881925, 926750, 934500]
maths_uptake = [758755, 749390, 786815, 842575, 856430]
lang_uptake = [729605, 719790, 754910, 807725, 825940]
lit_uptake = [572765, 582680, 601945, 623590, 614800]

# placing them in a list with a corresponding list for all the subject names so it can be plotted
subjects = [physics_uptake, chemistry_uptake, biology_uptake, compsci_uptake, geog_uptake, history_uptake, 
            french_uptake, spanish_uptake, combined_uptake, maths_uptake, lang_uptake, lit_uptake]
subject_names = ["Physics", "Chemistry", "Biology", "Computing", "Geography", "History", 
                 "French", "Spanish", "Combined Science", "Mathematics", "English Language", "English Literature"]
years = np.array([2021, 2022, 2023, 2024, 2025])

# a plot of all of the GCSEs together
# Colour has to be set to these random numbers as this avoids multiple lines being the same colour
for subject in subjects:
    plt.plot(years, subject, color=(random.randint(0, 1000)/1000, random.randint(0, 1000)/1000, random.randint(0, 1000)/1000))

plt.title("Uptake of physics in comparison to all other subjects")
plt.xlabel("Years") 
plt.ylabel("Number of Entries")
plt.legend(subject_names)
plt.show()

# plotting just the three sciences (physics, chemistry, biology)
for subject in subjects[:3]:
    plt.plot(years, subject)

plt.title("Uptake of physics in comparison to other sciences")
plt.xlabel("Years") 
plt.ylabel("Number of Candidates")
plt.legend(subject_names[:3])
plt.show()

# plotting everything but the core subjects of maths, english and combined for better comparison
for subject in subjects[:-4]:
    plt.plot(years, subject)

plt.title("Uptake of physics in comparison to other non-core subjects")
plt.xlabel("Years") 
plt.ylabel("Number of Candidates")
plt.legend(subject_names[:-4])
plt.show()

# statistics for A level uptake of key EBacc subjects from 2021 to 2025
physics_uptake = [37560, 36770, 35815, 40315, 42025]
chemistry_uptake = [55485, 54865, 57620, 58845, 59850]
biology_uptake = [63765, 66220, 68870, 69040, 66100]
history_uptake = [41585, 42885, 44545, 43405, 40940]
maths_uptake = [90290, 89605, 90845, 101230, 105755]
fm_uptake = [14850, 14520, 14535, 17420, 18730]
english_uptake = [57515, 53965, 53960, 56745, 53985]

# collate them into a list to be plotted
subjects = [physics_uptake, chemistry_uptake, biology_uptake, history_uptake, maths_uptake, fm_uptake, english_uptake]
subject_names = ["Physics", "Chemistry", "Biology", "History", "Mathematics", "Further Maths", "English"]
years = np.array([2021, 2022, 2023, 2024, 2025])

# plot all A level choices 
for subject in subjects:
    plt.plot(years, subject)

plt.title("Uptake of physics in comparison to all other subjects")
plt.xlabel("Years") 
plt.ylabel("Number of Entries")
plt.legend(subject_names)
plt.show()

# total participation in olympiads for each of the sciences
plt.bar(["Physics", "Chemistry", "Biology"], [5270, 7160, 8462])
plt.title("Participation in Science Olympiads, 2021")
plt.xlabel("Subject")
plt.ylabel("Participants")
plt.show()

# a graph to show the participation as a percentage of the total students for that subject
plt.bar(["Physics", "Chemistry", "Biology"], [5270/42025, 7160/59850, 8462/66100])
plt.title("Percentage participation in Science Olympiads, 2021")
plt.xlabel("Subject")
plt.ylabel("Participants")
plt.show()





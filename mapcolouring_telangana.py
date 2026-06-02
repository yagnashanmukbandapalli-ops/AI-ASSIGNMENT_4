telangana_districts = [
    "Adilabad","Bhadradri_Kothagudem","Hyderabad","Jagtial","Jangaon",
    "Jayashankar_Bhupalpally","Jogulamba_Gadwal","Kamareddy","Karimnagar",
    "Khammam","Kumuram_Bheem","Mahabubabad","Mahabubnagar","Mancherial",
    "Medak","Medchal","Mulugu","Nagarkurnool","Nalgonda","Narayanpet",
    "Nirmal","Nizamabad","Peddapalli","Rajanna_Sircilla","Rangareddy",
    "Sangareddy","Siddipet","Suryapet","Vikarabad","Wanaparthy",
    "Warangal_Rural","Warangal_Urban","Yadadri_Bhongir"
]

adjacent_districts = {
    "Adilabad": ["Kumuram_Bheem","Nirmal","Mancherial"],
    "Kumuram_Bheem": ["Adilabad","Mancherial"],
    "Mancherial": ["Adilabad","Kumuram_Bheem","Peddapalli","Nirmal"],
    "Nirmal": ["Adilabad","Mancherial","Jagtial"],
    "Jagtial": ["Nirmal","Karimnagar","Rajanna_Sircilla","Nizamabad"],
    "Rajanna_Sircilla": ["Karimnagar","Jagtial"],
    "Karimnagar": ["Peddapalli","Jagtial","Rajanna_Sircilla","Warangal_Urban"],
    "Peddapalli": ["Mancherial","Karimnagar","Warangal_Urban"],
    "Nizamabad": ["Jagtial","Kamareddy"],
    "Kamareddy": ["Nizamabad","Medak","Siddipet"],
    "Medak": ["Kamareddy","Sangareddy","Siddipet"],
    "Sangareddy": ["Medak","Rangareddy","Vikarabad","Medchal"],
    "Medchal": ["Hyderabad","Rangareddy","Sangareddy"],
    "Hyderabad": ["Medchal","Rangareddy"],
    "Rangareddy": ["Hyderabad","Medchal","Sangareddy","Vikarabad","Mahabubnagar"],
    "Vikarabad": ["Sangareddy","Rangareddy","Mahabubnagar"],
    "Mahabubnagar": ["Rangareddy","Vikarabad","Narayanpet","Wanaparthy","Jogulamba_Gadwal"],
    "Narayanpet": ["Mahabubnagar"],
    "Jogulamba_Gadwal": ["Mahabubnagar","Wanaparthy"],
    "Wanaparthy": ["Mahabubnagar","Nagarkurnool","Jogulamba_Gadwal"],
    "Nagarkurnool": ["Wanaparthy","Nalgonda"],
    "Nalgonda": ["Nagarkurnool","Suryapet","Yadadri_Bhongir"],
    "Yadadri_Bhongir": ["Nalgonda","Siddipet"],
    "Siddipet": ["Medak","Kamareddy","Yadadri_Bhongir","Jangaon"],
    "Jangaon": ["Siddipet","Warangal_Rural"],
    "Warangal_Rural": ["Jangaon","Warangal_Urban","Mahabubabad"],
    "Warangal_Urban": ["Warangal_Rural","Karimnagar","Peddapalli","Mulugu"],
    "Mulugu": ["Warangal_Urban","Jayashankar_Bhupalpally"],
    "Jayashankar_Bhupalpally": ["Mulugu"],
    "Mahabubabad": ["Warangal_Rural","Khammam"],
    "Khammam": ["Mahabubabad","Bhadradri_Kothagudem","Suryapet"],
    "Bhadradri_Kothagudem": ["Khammam"],
    "Suryapet": ["Nalgonda","Khammam"]
}

color_list = ["Red", "Green", "Blue", "Yellow"]

district_color = {}

def choose_district():
    for district_name in telangana_districts:
        if district_name not in district_color:
            return district_name
    return None

def can_assign(district_name, selected_color):
    for near_district in adjacent_districts.get(district_name, []):
        if district_color.get(near_district) == selected_color:
            return False
    return True

def color_map():
    if len(district_color) == len(telangana_districts):
        return True

    current_district = choose_district()

    for selected_color in color_list:
        if can_assign(current_district, selected_color):
            district_color[current_district] = selected_color

            if color_map():
                return True

            district_color.pop(current_district)

    return False

answer = color_map()

if answer:
    print("Telangana Map Coloring Solution:\n")

    for district_name in telangana_districts:
        print(district_name, "->", district_color[district_name])
else:
    print("No solution found")

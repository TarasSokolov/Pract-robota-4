def Open(file_name, mode):
    try:
        file = open(file_name, mode, encoding='utf-8')
    except:
        print("File", file_name, "wasn't opened!")
        return None
    else:
        print("File", file_name, "was opened!")
        return file
    
# Файли з відповідними іменами для варіанта 7
file1_name = "TF10_1.txt"
file2_name = "TF10_2.txt"
    
# ----а) створює текстовий файл TF10_1 із символьних рядків різної довжини----
file_1_w = Open(file1_name, "w")

if file_1_w != None:
    file_1_w.write("The flight number 1717 is postponed for 40 minute.\n")
    file_1_w.write("Boarding will start at 5 a.m. from gate 12.\n")
    file_1_w.write("Passenger 007 must go to terminal 3.\n")
    file_1_w.write("Weather forecast: 25 degrees, wind 15 km/h.\n")

    print("Information was succesfully added to TF10_1.txt!")
    file_1_w.close()
    print("File TF10_1.txt was closed!")
    
# ----б) читає вміст файлу TF10_1, вилучає всі цифри і записує у файл TF10_2 по 10 символів у рядок----
file_2_r = Open(file1_name, "r")
file_2_w = Open(file2_name, "w")

if file_2_r != None and file_2_w != None:
    text_content = ""
    for line in file_2_r:
        for char in line:
            # Вилучаємо всі цифри
            if char.isdigit():
                text_content = text_content + char

    # Записуємо у файл TF10_2 по 10 символів у рядок
    for i in range(0, len(text_content), 10):
        file_2_w.write(text_content[i:i + 10] + '\n')

    file_2_r.close()
    file_2_w.close()
    print("Files were closed!")
    
# ----в) читає вміст файлу TF10_2 і друкує його по рядках----
print("New sequence:")
file_3_r = Open(file2_name, "r")

if file_3_r != None:
    for line in file_3_r:
        print(line.rstrip('\n'))

    print("File TF10_2.txt was closed!")
    file_3_r.close()

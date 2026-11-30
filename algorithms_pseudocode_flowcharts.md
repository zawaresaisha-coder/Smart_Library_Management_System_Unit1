# Algorithms, Pseudocode and Flowchart Logic

## 1. Add Student
**Algorithm**
1. Start.
2. Read roll number.
3. Check whether roll number already exists; if yes, show error and stop this operation.
4. Read name, department, semester, subject marks and attendance.
5. Validate inputs.
6. Calculate average and grade.
7. Store the student record.
8. Display success message.

**Pseudocode**
```text
FUNCTION AddStudent
  READ roll_number
  IF roll_number already exists THEN
    DISPLAY duplicate error
    RETURN
  END IF
  READ name, department, semester
  READ subject marks and attendance
  VALIDATE all inputs
  average = SUM(marks) / COUNT(marks)
  grade = CalculateGrade(average)
  STORE student record
  DISPLAY success
END FUNCTION
```

**Flowchart logic**
```text
[START]
   |
[Enter student details]
   |
<Roll number already exists?>
  | Yes                 | No
[Show error]       [Validate details]
  |                     |
 [END]             <Inputs valid?>
                     | No       | Yes
                 [Show error] [Calculate average & grade]
                     |          |
                   [END]   [Save student record]
                                |
                         [Show success]
                                |
                              [END]
```

## 2. Search Student
**Algorithm:** Read roll number, search records, display matching record if found; otherwise display not-found message.

```text
FUNCTION SearchStudent
  READ roll_number
  FIND record with matching roll_number
  IF found THEN DISPLAY record
  ELSE DISPLAY "No student found"
END FUNCTION
```

**Flowchart:** `[START] -> [Enter roll number] -> <Record found?> -> Yes: [Display record] -> [END]; No: [Display not found] -> [END]`

## 3. Average Calculation
**Algorithm:** Add all subject marks and divide by number of subjects.

```text
FUNCTION CalculateAverage(marks)
  IF marks is empty THEN RETURN 0
  total = SUM(marks)
  average = total / COUNT(marks)
  RETURN average
END FUNCTION
```

**Flowchart:** `[START] -> [Read marks] -> [Calculate total] -> [Divide by number of subjects] -> [Display average] -> [END]`

## 4. Grade Calculation
**Algorithm:** Compare average against grade ranges and return the corresponding grade.

```text
FUNCTION CalculateGrade(average)
  IF average >= 90 RETURN "A+"
  ELSE IF average >= 80 RETURN "A"
  ELSE IF average >= 70 RETURN "B"
  ELSE IF average >= 60 RETURN "C"
  ELSE IF average >= 50 RETURN "D"
  ELSE RETURN "F"
END FUNCTION
```

**Flowchart:** `[START] -> [Read average] -> [Check grade ranges in descending order] -> [Return matching grade] -> [END]`

## 5. Display Menu / Exit
```text
WHILE true
  DISPLAY menu
  READ choice
  IF choice = 1 CALL AddStudent
  ELSE IF choice = 2 CALL DisplayStudents
  ELSE IF choice = 3 CALL SearchStudent
  ELSE IF choice = 4 CALL ShowGrade
  ELSE IF choice = 5 DISPLAY goodbye and EXIT
  ELSE DISPLAY invalid choice
END WHILE
```

**Flowchart logic:** `[START] -> [Display menu] -> [Read choice] -> <Choice 5?> -> Yes: [Goodbye] -> [END]; No: [Run selected operation / show invalid choice] -> [Display menu]`

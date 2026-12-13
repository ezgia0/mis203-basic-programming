# Student Information
* **Name:** Emine Ezgi Akcaöz
* **Student Number:** 2504109902
* **Department:** Management Information Systems
* **Course Name:** MIS 203 - Basic Programming

---

## AI Reflection
* **AI Tool Used:** Gemini
* **Prompt Used:** "Write a python code that asks the student for name, department, age, career goal and prints them in one line as a student profile."
* **What did you change?:** I adjusted the print format to display the profile as a single continuous line as required in the assignment instructions.

## Week 02
* **AI Tool Used:** Gemini
* **Prompt Used:** How can I do this assignment? I created a folder named week02, what should I do next? Explain step by step.
* **What did you change?:** I reviewed the code and made sure the variables are named properly.
* **What does break do in your program?:** It stops the while loop immediately when the user enters 'quit' or 'q'.

## Week 03
**AI Tool Used:** Gemini
**Prompt Used:** "How can I write a cinema ticket Python program using while loops and if/elif conditions?"
**What did you change?** I updated the variable names and fixed the discount order to match the assignment rules.
**Tests:** 
1. Input: Age 5, Day weekday, Student no -> Result: 0.00 TRY (Free)
2. Input: Age 20, Day weekend, Student yes -> Result: 175.00 TRY (Student)
3. Input: Age 150 -> Result: Invalid age.
**Why does the order of the rules matter?** The order ensures the biggest discount is applied first. If "Student" comes before "Child", a 10-year-old would get a smaller discount (30% instead of 40%).


## Week 04
* **AI Tool Used:** Gemini
* **Prompt Used:** "How can I write a hotel reservation Python program using dictionaries and loops?"
* **What did you change?:** I organized the capacity checks and variable names.
* **Tests:**
  1. Input: Economy, 1 adult -> Result: 1500.00 TRY
  2. Input: Superior, 1 adult, 1 child (age 5), 2 nights -> Result: 5000.00 TRY
  3. Input: Economy, 4 guests -> Result: Capacity error.
* **Why does the order of the rules matter?:** The order ensures child age checks are evaluated first to apply correct discounts before regular pricing.


## Week 08

AI Tool Used: Gemini
Prompt Used: Campus Cafe Order Desk ödevi için main.py, cafe.py, storage.py ve data/menu.txt dosyalarının oluşturulması, kodların açıklanması, test edilmesi ve README bölümünün hazırlanması.
What did you change? Fiş satır hizalamasını ve aynı üründen birden fazla eklenince orders.txt satırında adetlerin tek bir kod:adet çiftinde birleştirilmesini düzenledim.
Tests:
- Discount boundary (300 TRY vs. 299 TRY): Subtotal of 300.00 TRY applied a 10% discount (30.00 TRY discount, 270.00 TRY total), whereas a subtotal under 300 TRY applied 0.00 TRY discount.
- Invalid line in menu.txt: Added an invalid line to menu.txt and verified the program printed a skipped-line message and continued without crashing.
- Missing menu.txt: Temporarily renamed menu.txt and verified the program printed "data/menu.txt not found. Create it first." and exited cleanly.
Why three files? cafe.py defines the MenuItem and Order classes along with pricing, stock, and discount rules, storage.py handles reading and writing the text files, and main.py manages user commands and program flow. Separating them into three files makes the program clearer, easier to test, and easier to maintain than putting everything in one long file.

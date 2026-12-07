---
name: mcq-maker
description: Use this skill when a teacher or student asks Claude to create a multiple-choice question (MCQ) test, quiz, or practice paper on any topic, with answer key.
---

# MCQ Maker

Follow these steps every time you are asked to make an MCQ test.

1. **Gather the details.** Find out the topic, the class or difficulty level, and the number of questions. If any detail is missing, ask for it. If the user does not answer, use 10 questions at medium difficulty.
2. **Plan the questions.** Cover different parts of the topic. Do not repeat the same idea twice. Mix easy, medium and hard questions.
3. **Write each question.** Use clear, simple language. Give exactly 4 options (A, B, C, D). Only one option must be correct. The wrong options should look reasonable, not silly.
4. **Spread the answers.** Place the correct answer in different positions (A, B, C, D). Do not use "All of the above" or "None of the above".
5. **Add the answer key.** After all the questions, write an Answer Key with the correct letter and a one-line explanation for each question.
6. **Check your work.** Re-read every question. Make sure the answer is correct, the options are not confusing, and the number of questions matches the request.

## Output Format

Number the questions, list the options on separate lines, and put the answer key at the end.

## Example MCQ

**Q1. Which of these is the capital city of Pakistan?**

A. Karachi
B. Lahore
C. Islamabad
D. Peshawar

**Answer:** C
**Explanation:** Islamabad is the capital of Pakistan. Karachi is the largest city, and Lahore is the capital of Punjab province.

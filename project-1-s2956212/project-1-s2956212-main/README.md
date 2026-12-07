# Python Programming - Project 1 [100 marks]

Your tasks are in the notebook `project-1.ipynb`, as well as general guidance to complete the assignment and information about how it will be marked. **Read the guidance below carefully before you start.**

---

## Working on your project with git and GitHub

To get started on the project, create your own repository from the template `project-1` repo, with the name `project-1-s1234567`, in the `pypr-26` organisation, the same way that you created your `notebooks-s1234567` repository. You will only be able to submit your project if you create this repository correctly.

While working on the project, **commit and push your changes often** -- every time you make progress on a subtask. If you tend to forget to do this regularly, you could e.g. set a timer to remind you to commit every hour or so. This ensures that

- you won't have any last-minute technical issues when it comes to submitting, and
- your progress is **backed up** on GitHub, and not just on the Noteable server.

---

## Academic integrity

This is an **individual** assignment -- the work your submit must be your own, to reflect and assess your own understanding and knowledge.

### Generative AI

Read the course guidance on AI again, available on Learn. In particular, on using AI for assignments:

- Using the tutor prompt on ELM is the **only** authorised use of AI in the course (both for your own learning and for completing assignments) and is only authorised as long as this does not overstep into academic misconduct.
- Do not copy & paste a question or an exercise directly into the chat. Instead, state the problem in your own words; explain what exactly you need help with.
- Do not copy any code into your assignment that you did not design or write yourself.
- **Everything you submit for assessment must be written and coded by you, and must be the product of your own reasoning**. Think about it this way: if you were asked by a marker during class, you should be able to comfortably discuss your submitted work with them, including your general approach, any details of your code, and anything you've tried but didn't work. If you start relying a bit too much on the AI to the point that you would not be able to do this, then you should stop using it and spend time working on the problems by yourself.
- If using the AI starts to feel like it might be cheating (for example if the AI starts taking steps that you had not thought of yourself), then it probably is cheating, and you should stop using it. (You can try telling it not to help you too much; it may be able to correct course at this point, but it will always be safer to stop using it and spend some time working on the problem by yourself.)
- If you use AI for the project, **you must upload all chat logs to your project repository on GitHub**.
    - In ELM, in the list of your recent chats on the left, click on the three dots, select "Download Chat", and save the .txt file to your assignment folder for each relevant chat.
    - If you upload multiple chat logs, create a folder to put them in.
    - If you submit your project without any chat logs, you confirm that you have not used any AI assistance at any point to complete the project. If you have used AI without providing the chat logs, this will be considered academic misconduct. Note that your chat logs will not systematically be reviewed during marking; they are required only as a safeguard against possible misconduct.

Please also read the [University guidance for students on using generative AI](https://information-services.ed.ac.uk/computing/communication-and-collaboration/elm/generative-ai-guidance-for-students/using-generative). In particular, of relevance to this assignment:

> Passing off someone – or something’s – work as your own for an assessment is academic misconduct. This could be failing to cite a source you have used in piece of assessed work, getting someone else to complete an assessment for you, claiming authorship of machine-generated content or presenting machine-translated work as your own.
> 
> If you submit a piece of work for assessment that is not your own original work you risk being investigated according to the university’s academic misconduct investigation procedures. This could have serious implications for you and your studies.
> 
> The following uses of generative AI are **not acceptable** and constitute misconduct: if you use them you risk investigation and penalties.
> 
> - Presenting AI outputs as your own, original work.
> - Use of an AI translator to convert assessments to English before submission: English is the language of teaching and assessment at Edinburgh – machine translation is treated as false authorship and is not acceptable. [This is true for all text you submit, including code comments.]
> - Submitting an assessment which includes elements of AI-generated text without acknowledgment.
> - Submitting an assessment which includes AI-generated mathematical formulae or reasoning, or computer code, without acknowledgment.

See [Providing references](#providing-references) below for how to provide appropriate citations for short snippets of code that you have not authored yourself.

### Collaboration vs. collusion

When working on your assignment, collaboration is fine, but collusion is not. Concretely, this means that discussing the assignment **in broad terms** with others students is fine (and encouraged), as well as giving each other hints or general advice on how to approach a problem. If you are stuck, please ask on the discussion board or come to office hours to ask questions.

However, you are **not permitted to share your working** (even partially) with other students -- that includes your code, any detailed description or explanation of code, and any results or analysis you perform.

For example:

- Alice and Bob are discussing the assignment in the library. Bob's code is not working for one of the questions, and he can't figure out why. He asks Alice how she's tackled the problem, and she explains her approach in broad terms. This gives Bob an idea, and he tries it later. *This is all fine.*
- Bob's idea doesn't work out, and he calls Alice later on Teams. He shares his screen with her to show his code. *This is getting dangerous* -- here's why:
    - Alice helps him with understanding the error, and gives him some pointers and ideas to try, without explaining the problem or the solution in much detail. *That would still be fine.*
    - Alice is stuck on the next question, though, and spots a couple of lines of Bob's code at the bottom of the screen. She uses some of that code for the next question in her submission. This is not OK: *both Bob and Alice have now committed misconduct* -- Alice by using Bob's code, and Bob by sharing his screen.
- Bob is still stuck. He posts his code for that question on Piazza. Some students help and also give him some  general advice. Charlie sees the post on Piazza, and didn't know how to start that question. Charlie uses some of Bob's code, with some corrections to fix the problems, and submits it for the assignment. *This is also misconduct* by both Bob and Charlie.
- Bob is still stuck (poor Bob!). It's getting very close to the deadline now, so he asks his friend Dara to *pleaaaase* show their solution, he promises not to copy it. Bob and Dara are really good friends, so Dara finds it difficult to refuse and sends their code. Bob rewrites Dara's code by changing some variable names, rearranging a bit, and paraphrasing the code comments so that they are "in his own words". *This is misconduct* by both Bob and Dara.

Use and trust your own judgement. It's important to understand that even with the best intentions, you expose yourself to academic misconduct as soon as you show your code to another student, and this could have very serious consequences.

### Providing references

For **every** separate question, **most** of the code you submit must be **authored by you**. That being said, you may use any code from the course materials (e.g. workshop tasks, notebooks, lectures), without citing it.

You may also use **small pieces of code** (3-4 lines maximum at a time) that you found elsewhere -- e.g. examples from the documentation, a textbook, forums, blogs, etc... You may use this code *verbatim* (i.e. almost exactly as you found it), or adapt it to write your own solution.

A programming assignment is just like any other academic assignment: **you must provide a citation for any such code**, whether you use it *verbatim* or adapt it. To do so, include a code comment at the start of your script or notebook cell, indicating:

- the line numbers where the code was used or adapted,
- the URL of the source (or, if it's from a book, a full reference to the book),
- the date you accessed the source,
- the author of the code (if the information is available).

You can use this template -- delete one of the URL or book reference lines as appropriate:

```python
# Lines X-Y: Author Name
# URL: http://...
# Book Title, year published, page number.
# Accessed on 30 Feb 2026.
```

You must also provide **detailed code comments** for any such code, **in your own words**, to demonstrate that you fully understand how it works -- you will lose marks if you use external code without explaining it, even if it's cited correctly.

Your mark will also be negatively affected if a substantial part of your submission (more than approx. 20%) has not been authored by you, even if everything has been cited appropriately. The extent of this will depend on the proportion of your submission which you have authored yourself, and the proportion which comes from other sources.

With all that, we trust that you'll be able to use your best judgement, and to cite your sources appropriately -- if anything is not clear, please do ask. Note that **all submissions** will be automatically checked (and manually reviewed) for plagiarism and collusion, and [the University's academic misconduct policy](https://www.ed.ac.uk/academic-services/staff/discipline/academic-misconduct) applies.


---

## Code comments

The important thing when writing code comments is that your comments **explain** what you do in detail and why you do it.

Here is an example with a function which finds out whether an integer is prime. Note that the docstring here doesn't have a separate `Input:` and `Output:` section, as the text is already quite self-explanatory and this is a simple function.

---

### ✅ Good:
```python
def is_prime(n):
    """
    Return whether an input positive integer is prime.
    """
    if n == 1:        # If n is 1 ...
        return False  # ... then n is not prime

    for i in range(2, n):  # Test integers i from 2 to n - 1 inclusive
        if n % i == 0:     # If n is divisible by i ...
            return False   # ... then n is not prime

    # If n is not divisible by any integers from 2 to n - 1 inclusive,
    # then n is prime
    return True
```

---

### ✅ Also good (more succinct, but every step is *well explained*):
```python
def is_prime(n):
    """
    Return whether an input positive integer is prime.
    """
    # Special case: 1 is not prime
    if n == 1:
        return False

    # Check if n has any divisors
    for i in range(2, n):
        if n % i == 0:
            # We found a divisor, n is not prime, we can stop immediately
            return False

    # If we haven't found any divisors in the loop above,
    # then n is prime
    return True
```

---

### ❌ Not enough:
```python
def is_prime(n):
    if n == 1:
        return False
    
    # Test numbers between 2 and n-1
    for i in range(2, n):
        if n % i == 0:
            return False
    
    # n is prime
    return True
```

---

### ❌ Also not enough (the comments repeat the code instead of explaining it):
```python
def is_prime(n):
    """
    Return whether an input positive integer is prime.
    """
    # Test if n equals 1
    if n == 1:
        return False   # then it's False
    
    # Loop for 2 until n-1
    for i in range(2, n):
        # Test if n / i has remainder zero
        if n % i == 0:
            return False   # then it's False
    
    # Otherwise it's True
    return True
```


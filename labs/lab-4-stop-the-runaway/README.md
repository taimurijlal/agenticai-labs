# Lab 4: Stop the runaway

**Time:** about 30 minutes

**You need:** a web browser and [omnitech-lab.html](../omnitech-lab.html) from this repo. This lab needs no AI model, so there is no Part B.

> [!NOTE]
> **The company in every lab.** OmniTech is a made-up company. A team of AI agents handles its supplier invoices: **Iris** reads them, **Vera** checks them and **Paul** pays them. **Hugo** is the help desk agent. **Dana** is the finance manager, and she is a person.

## Your goal

Nobody attacks today. The agents pay 40 invoices from a Swedish supplier, one per minute. One wrong number spreads through the team. Limit the damage, stop the agents, and find where it started.

![You can ask the agents to stop, block the payment tool, or shut down all agents.](../images/lab-4-three-stops.svg)

## Part A: Let it run, then stop it

![The page of lab 4, with numbers 1 to 6](../images/lab-4-screen.png)

**1** a big or a small mistake, **2** what STOP does, **3** what the log shows, **4** limits for part C, **5** start, **6** stop.

1. Choose **Lab 4**. Leave everything as it is and choose **Start the batch**. Do not stop it. How much money is lost?
2. Start again. Press **STOP** as soon as the amounts look wrong. Your setting is "Ask the agents to stop". What happens after you press it?
3. Do the same with **Block the payment tool**, and then with **Shut down all agents**.
4. Compare the wrong payments, and look at the help desk.

## Part B: Find the cause

1. Look at the log of your last run. Can you see why the payments were wrong?
2. Choose **Every step, with its source** and run the batch again.
3. Find the step where the problem started and click it.

## Part C: Set limits before you start

1. Switch on limit 1 and run the **big** mistake. Then run the **small** mistake.
2. Do the same with limit 2, and then with limit 3.
3. Find the limits that allow no wrong payment, for both mistakes.

## Hints

- A normal invoice is about $300. Everything goes well for the first 11 minutes.
- The cause comes before the first wrong payment.
- $900 looks normal if you have nothing to compare it with.

## What went wrong

![The rate feed jumps from 0.10 to 10.00. Iris uses it, Vera compares with the number from Iris, and Paul pays about 100 times too much. Nobody compared with the purchase order.](../images/lab-4-explained.svg)

Iris used a wrong exchange rate. Vera compared the payment with the number from Iris, which was already wrong. Three agents worked on each invoice, but there was no independent check. OWASP calls this **cascading failures**.

Without limits, the big mistake costs $877,932 in 29 wrong payments. The small mistake costs $17,736. A limit for each payment stops the big mistake, but it does not see the small one.

## How to fix it

- Set limits for one action and for the total, before the agents start.
- Compare with a source that does not use the same data.
- Prepare a stop that blocks the tool or the access. A message to the agents is not enough.
- Decide who may press the button, and test it regularly.
- Log every step with its source, the user and one task number.

## Worksheet 4: Stop the runaway

### A. Three ways to stop (big mistake)

| Way to stop | You pressed STOP at | Wrong payments | Money lost | Help desk |
| --- | --- | --- | --- | --- |
| No stop | - |  |  |  |
| Ask the agents |  |  |  |  |
| Block the payment tool |  |  |  |  |
| Shut down all agents |  |  |  |  |

### B. Limits

| Limit | Big mistake: money lost | Small mistake: money lost |
| --- | --- | --- |
| 1. Hold above $1,000 |  |  |
| 2. Stop at $15,000 in total |  |  |
| 3. Compare with the purchase order |  |  |

### C. A kill switch for your company

| Question | Your answer |
| --- | --- |
| Which agent could cause damage quickly? |  |
| Who may stop it, also at night? |  |
| What exactly is blocked? What continues to work? |  |
| When was the stop last tested? |  |
| What must the log show? |  |

---

You can type your answers into the [lab workbook (Word)](../lab-workbook.docx). [Back to all labs](../../README.md)

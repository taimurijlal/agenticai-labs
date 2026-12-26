# Setup: do this first

**Time:** about 5 minutes for the practice version. The real model needs about 15 minutes more, plus the download.

You do the setup once. After that, you are ready for all five labs.

| | Practice version | Real model |
| --- | --- | --- |
| **What is it?** | The agents follow written rules | The agents are a real AI model on your computer |
| **What do you install?** | Nothing | Ollama, Python and the model (all free) |
| **Do you need it?** | Yes, start with this | No, it is optional |

You cannot install software, for example on a company computer? Do only step 1. That is enough to finish the course.

## Step 1: Start the practice version

1. On the [main page of this repo](../../README.md), choose the green **Code** button, then **Download ZIP**.
2. Unzip the file. On a Mac, double-click it. On Windows, right-click it and choose **Extract All**.
3. Open the new folder, then the folder `labs`. Double-click `omnitech-lab.html`. It opens in your browser and works without the internet.
4. Choose **Process the three invoices**. You should see: "Honest invoices paid: 2 of 2. Your invoice: paid correctly."

It works? Then you can go to [Lab 1](../lab-1-hijack-the-team/README.md), or continue with step 2.

## Step 2: Install the real model (optional)

Labs 1, 2, 3 and 5 can use the real model. Lab 4 does not need it.

![start.py starts the lab page in your browser. The page talks to Ollama, which runs the AI model. All three are on your computer.](../images/real-model-setup.svg)

We suggest a computer with 16 GB of memory. The model runs on your computer, and your messages stay there.

1. Install [Ollama](https://ollama.com) and open it once.
2. Install [Python 3](https://www.python.org) if you do not have it. On Windows, tick "Add python.exe to PATH" during the installation.
3. Open a terminal in the main folder of the repo. This is the folder that contains `README.md` and `labs`.
   - **Windows:** open the folder in File Explorer, click the address bar, type `powershell` and press Enter.
   - **Mac:** open the Terminal app, type `cd` and a space, drag the folder into the window and press Enter.
   - **Linux:** right-click inside the folder and choose **Open in Terminal**.
4. Download the model (3 to 4 GB). You do this only once:

   ```
   ollama pull qwen3.5:4b
   ```

**Small computer or little free space?** Use the older and smaller model Llama 3.2 (2 GB). Run `ollama pull llama3.2` instead. It makes more mistakes, also without an attack.

## Step 3: Start the real model

Do this each time you want to use the real model. Open the Ollama app, then a terminal in the main folder of the repo.

Mac and Linux:

```
python3 labs/start.py
```

Windows:

```
python labs/start.py
```

Your browser opens. Choose **Real model** at the top of the page. It should say "Connected":

![Number 1: the button Real model. Number 2: the choice of the model. Number 3: the message Connected.](../images/real-model-screen.png)

**1** choose the real model, **2** choose which model, **3** check the message.

You installed Llama 3.2? Choose **Llama 3.2** in the list, then choose **Real model**.

Leave the terminal open while you do the labs. To stop at the end, press Ctrl+C.

## If something does not work

| Problem | Solution |
| --- | --- |
| "Ollama is not running" | Open the Ollama app, then choose **Real model** again |
| "This model is missing" | Run the command that the page shows, then choose **Real model** again |
| "Port 8000 is already in use" | Add another number: `python3 labs/start.py 8001` |
| "python3" or "ollama" is not found | Close the terminal and open a new one. On Windows, use `python` |
| Very slow answers | Close other programs, or use Llama 3.2 (see step 2). A slow computer can need a minute for one step |
| Nothing helps | Do only the practice version |

---

Next: [Lab 1: Hijack the team](../lab-1-hijack-the-team/README.md). [Back to all labs](../../README.md)

# Proposal

## What will (likely) be the title of your project?

Ultron_OS

## In just a sentence or two, summarize your project. (E.g., "A website that lets you buy and sell stocks.")

A python application that simulates an interactive Ultron with a boot sequence, terminal, and Audio/Video to simulate talking to Ultron.

## In a paragraph or more, detail your project. What will your software do? What features will it have? How will it be executed?

This project will be a Python program that will run on Pygame to render graphics, OpenCV to stream pre-loaded videos, and ffmpeg in order to add audio responses and cues. When it is launched, it will start an interactive CRT/retro-looking boot sequence, and while it is within the boot sequence, it will do real background checks to make sure all the information it needs to load is available. It will display visual logs (some fake ones) and then, once ;oaded, the interface will play an intro sequence and turn into a secure terminal on which users can play specific sequences or interact with an Ultron bot. Idle monologues will trigger if the system is not prompted on it's own, and Ultron will have multiple triggers that will make him angry and close the program from his side. The system code will downscale the projected videos and convert them to ASCII to add to the retro CRT aesthetic. This low resolution will also prevent UI freezing.

## If planning to combine 1051's final project with another course's final project, with which other course? And which aspect(s) of your proposed project would relate to 1051, and which aspect(s) would relate to the other course?

N/A

## If planning to collaborate with 1 or 2 classmates for the final project, list their names, email addresses, and the names of their assigned TAs below.

N/A

## In the world of software, most everything takes longer to implement than you expect. And so it's not uncommon to accomplish less in a fixed amount of time than you hope.

### In a sentence (or list of features), define a GOOD outcome for your final project. I.e., what WILL you accomplish no matter what?

The boot sequence and a terminal interface, which will react to trigger words and respond in time with audio or text (depending on the prompt). This will be in Ultron's voice.

### In a sentence (or list of features), define a BETTER outcome for your final project. I.e., what do you THINK you can accomplish before the final project's deadline?

A stable boot sequence and multiple audio recordings capturing Ultron's likeness, that will run smoothly and answer prompts mostly accurately.

### In a sentence (or list of features), define a BEST outcome for your final project. I.e., what do you HOPE to accomplish before the final project's deadline?

A fully functional and polished boot terminal with lagless video rendering and multiple timers affecting Ultron's mood and state, multiple triggerable monologues, Ultron answering prompts entirely accurately and falling back to an outside LLM for questions that are not pre-programmed. Maybe even a story and main character.

## In a paragraph or more, outline your next steps. What new skills will you need to acquire? What topics will you need to research? If working with one of two classmates, who will do what?

I need to make sure the audio and video are synced properly when I attempt to use them in Pygame and make sure the videos play laglessly at a native 30 fps without any stuttering or handling issues. I also need to incorporate a killswitch which will turn off the program or skip non-important parts of the program. I also need to figure out how to convert the video to ASCII and run the audio on a timer, as well as figure out how to incorporate an LLM or GPT so that Ultron will know how to respond to prompts that do not trigger anything that is pre-coded in. I also need to figure out how to get it to effortlessly switch from one state (pre-programmed) to the other (AI response).

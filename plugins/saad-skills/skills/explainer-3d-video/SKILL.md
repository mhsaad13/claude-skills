---
name: explainer-3d-video
description: Plan and make a short 3D educational video that explains one concept from a lesson (biology, medicine, physics, any science), in any language. Covers choosing the concept, checking every fact, writing the script and shot table, making accurate 3D stills and motion with an AI video tool such as Google Flow, captions, and stopping at a 5 to 10 second sample for approval. Use when the user sends a lesson, PDF or topic and wants a 3D or animated explainer or an educational video, or asks for a sample before a full video.
---

# 3D explainer video from a lesson

AI video tools make beautiful pictures that are often wrong. This skill puts the checking first: facts before the script, a correct still before any motion, and a short sample before the full video.

Request: $ARGUMENTS

## What to avoid

- Still pictures standing in for motion. A slow zoom on a drawing is not animation.
- Text or labels made by the image model. They come out as gibberish, so add them in the edit.
- Spending credits without telling the user the cost first. Purchases, upgrades and installs need a yes.

## Order of work

1. **Read the whole lesson.** Pick one concept that is visual, has something at stake, and has a cause the viewer can see. One video explains one "why".
2. **Check every claim** against at least one outside source, such as a professional manual, a university course or a peer-reviewed review. Keep a table: claim, in the lesson or not, source. List what the lesson says differently, mark any claim with no source yet, and keep contested points out of the script.
3. **Look at two or three reference videos,** if you can open them. Note what to take and what to avoid. Report only what you saw: stills are not the full video.
4. **Write the script and shot table** in one file: time, spoken line, 3D picture, on-screen text. 60 seconds is about 130 to 150 spoken words. Open with the question and answer it last.
5. **Make the sample only:** shot 1, 5 to 10 seconds, with voice and captions. It must show the real look and the hardest movement. Then stop and ask.
6. **Make the full video after a yes.** One clip per shot, then the edit.

If you can't use a video tool from here, deliver the fact table, the script, the shot table and the prompts, and say that the sample still has to be made.

## Making the 3D

These steps were worked out in Google Flow in December 2026. They fit any tool that can edit a still and animate between a start and an end frame. Prices and free credits change, so read the cost shown before each generation and tell the user.

**The method: still, corrected still, second state, then motion.**

1. Generate the normal state as a still. Describe the structure as a path: what starts where, what it passes, what it joins. Then give style, light, background, and what must not appear.
2. **Zoom in and trace the structure with your eyes.** A still can look beautiful and connect two parts that never touch in reality. Fix it with an edit prompt that says what is wrong, what connects to what, and what stays the same.
3. Make the second state (swollen, blocked, broken, open) as an **edit of the corrected still**, asking for the same camera, framing and light. The two frames then match.
4. Set the first state as the start frame and the second as the end frame. Describe the movement as one continuous action, and generate. In Flow, save the edited version to the project first, or the end-frame picker may not offer it.
5. A clip can overshoot and then settle back to the end frame. Cut at the peak and slow the last second.
6. Look at frames across the whole clip. Reject it if a part detaches, appears or disappears, or if the movement is only a cross-fade.

Colour can carry the meaning: one colour for healthy, one for the problem, grey for dead or stopped. Motion prompts that work are calm: a locked camera, one single movement, "the scene contains only...". Busy prompts add things nobody asked for.

Leave any rights or terms prompt for the user to accept. If the tool can't show a movement correctly, Blender can, with full control.

## Voice

Use the user's own recording, or a voice tool whose licence covers how the video will be used. Work from word timings when the tool gives them, because they drive the captions. If you can't listen to audio, transcribe it to check the words and say that nobody has listened to it yet.

## Edit and check

- For vertical platforms: 1080x1920, H.264, AAC, about -14 LUFS.
- Captions large, one short phrase at a time, timed to the voice, with key words in a second colour. Keep them clear of the platform's buttons.
- Show the most striking image in the first 2 seconds.
- Check the finished file, not the plan: a contact sheet of frames across the clip, caption spelling and accents, duration, loudness.
- For health topics, add a line saying the video is educational and does not replace medical advice. Mark the video as AI-made when posting.

## Sample report

Lead with the question to answer: keep going, or change what? Then give the file, the concept in one line, what looks weak, what the full video will cost, and anything in the lesson that other sources contradict.

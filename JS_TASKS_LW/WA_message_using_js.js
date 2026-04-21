<!DOCTYPE html>
<html>
<head>
  <title>Record Video and Send via Email</title>
</head>
<body>

<video id="videoPreview" width="320" height="240" autoplay muted></video>
<br>
<button id="startBtn">Start Recording</button>
<button id="stopBtn" disabled>Stop & Send</button>

<script>
let mediaRecorder;
let recordedChunks = [];

const video = document.getElementById("videoPreview");
const startBtn = document.getElementById("startBtn");
const stopBtn = document.getElementById("stopBtn");

navigator.mediaDevices.getUserMedia({ video: true, audio: true })
  .then(stream => {
    video.srcObject = stream;

    mediaRecorder = new MediaRecorder(stream);

    mediaRecorder.ondataavailable = e => {
      if (e.data.size > 0) recordedChunks.push(e.data);
    };

    mediaRecorder.onstop = () => {
      const blob = new Blob(recordedChunks, { type: "video/webm" });
      const formData = new FormData();
      formData.append("video", blob, "recorded_video.webm");

      fetch("http://localhost:3000/send-video", {
        method: "POST",
        body: formData
      })
      .then(res => res.json())
      .then(data => alert(data.message))
      .catch(err => alert("Error sending video: " + err));

      recordedChunks = [];
    };

    startBtn.onclick = () => {
      mediaRecorder.start();
      startBtn.disabled = true;
      stopBtn.disabled = false;
    };

    stopBtn.onclick = () => {
      mediaRecorder.stop();
      startBtn.disabled = false;
      stopBtn.disabled = true;
    };
  })
  .catch(err => alert("Failed to access camera: " + err));
</script>

</body>
</html>

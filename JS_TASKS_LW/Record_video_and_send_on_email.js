<!DOCTYPE html>
<html>
<head>
  <title>Record and Send Video</title>
</head>
<body>

<video id="preview" width="320" height="240" autoplay muted></video>
<br>
<button id="start">Start Recording</button>
<button id="stop" disabled>Stop & Send</button>

<script>
let mediaRecorder;
let recordedChunks = [];

const preview = document.getElementById("preview");
const startBtn = document.getElementById("start");
const stopBtn = document.getElementById("stop");

navigator.mediaDevices.getUserMedia({ video: true, audio: true })
  .then(stream => {
    preview.srcObject = stream;

    mediaRecorder = new MediaRecorder(stream);

    mediaRecorder.ondataavailable = function (e) {
      if (e.data.size > 0) recordedChunks.push(e.data);
    };

    mediaRecorder.onstop = function () {
      const blob = new Blob(recordedChunks, { type: 'video/webm' });
      const formData = new FormData();
      formData.append('video', blob, 'recorded_video.webm');

      fetch('http://localhost:3000/send-video-email', {
        method: 'POST',
        body: formData
      })
      .then(res => res.json())
      .then(data => alert(data.message))
      .catch(err => alert('Upload failed: ' + err));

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
  .catch(err => alert("Webcam error: " + err));
</script>

</body>
</html>

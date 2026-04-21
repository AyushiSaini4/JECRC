<!DOCTYPE html>
<html>
<head>
  <title>Take Photo</title>
  <style>
    video, canvas {
      display: block;
      margin: 10px auto;
      max-width: 100%;
    }
  </style>
</head>
<body>
  <h2 style="text-align:center">Take Photo Using JavaScript</h2>
  <video id="video" width="320" height="240" autoplay></video>
  <button onclick="takePhoto()">Take Photo</button>
  <canvas id="canvas" width="320" height="240"></canvas>

  <script>
    const video = document.getElementById('video');
    const canvas = document.getElementById('canvas');
    const context = canvas.getContext('2d');

    // Ask for webcam access
    navigator.mediaDevices.getUserMedia({ video: true })
      .then(stream => {
        video.srcObject = stream;
      })
      .catch(err => {
        alert("Camera access denied or not available: " + err);
      });

    function takePhoto() {
      context.drawImage(video, 0, 0, canvas.width, canvas.height);
    }
  </script>
</body>
</html>

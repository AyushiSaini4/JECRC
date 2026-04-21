<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <title>Capture Photo</title>
  <style>
    video, canvas {
      display: block;
      margin: 10px auto;
    }
  </style>
</head>
<body>

<video id="webcam" width="320" height="240" autoplay></video>
<canvas id="snapshot" width="320" height="240" style="display: none;"></canvas>
<button onclick="capturePhoto()">Capture Photo</button>

<script>
  const webcam = document.getElementById('webcam');
  const snapshot = document.getElementById('snapshot');
  const context = snapshot.getContext('2d');

  // Function to access the webcam
  async function startWebcam() {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ video: true });
      webcam.srcObject = stream;
    } catch (err) {
      console.error('Error accessing webcam:', err);
      alert('Unable to access webcam.');
    }
  }

  // Function to capture a photo from the webcam
  function capturePhoto() {
    context.drawImage(webcam, 0, 0, snapshot.width, snapshot.height);
    snapshot.style.display = 'block'; // Show the captured photo
  }

  // Start the webcam when the page loads
  window.addEventListener('DOMContentLoaded', startWebcam);
</script>

</body>
</html>

<!DOCTYPE html>
<html>
<head>
  <title>Capture & Email Photo</title>
</head>
<body>

<video id="video" width="320" height="240" autoplay></video>
<canvas id="canvas" width="320" height="240" style="display:none;"></canvas>
<button onclick="capturePhoto()">Capture & Send</button>

<script>
  const video = document.getElementById('video');
  const canvas = document.getElementById('canvas');
  const context = canvas.getContext('2d');

  // Start webcam
  navigator.mediaDevices.getUserMedia({ video: true })
    .then(stream => { video.srcObject = stream; })
    .catch(err => alert("Webcam error: " + err));

  // Capture photo and send to backend
  function capturePhoto() {
    context.drawImage(video, 0, 0, canvas.width, canvas.height);
    canvas.toBlob(blob => {
      const formData = new FormData();
      formData.append('photo', blob, 'captured.png');

      fetch('http://localhost:3000/send-photo-email', {
        method: 'POST',
        body: formData
      })
      .then(res => res.json())
      .then(data => alert(data.message))
      .catch(err => alert("Failed to send: " + err));
    }, 'image/png');
  }
</script>

</body>
</html>

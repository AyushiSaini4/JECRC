<!DOCTYPE html>
<html>
<head>
  <title>Capture and Email Photo</title>
  <script src="https://cdn.emailjs.com/dist/email.min.js"></script>
  <script>
    emailjs.init("YOUR_PUBLIC_KEY"); // Replace with your EmailJS public key
  </script>
  <style>
    video, canvas { display: block; margin: 10px auto; }
  </style>
</head>
<body>

<video id="video" width="320" height="240" autoplay></video>
<canvas id="canvas" width="320" height="240" style="display:none;"></canvas>
<button onclick="captureAndSend()">Capture & Send</button>

<script>
  const video = document.getElementById("video");
  const canvas = document.getElementById("canvas");
  const context = canvas.getContext("2d");

  // Start the webcam
  navigator.mediaDevices.getUserMedia({ video: true })
    .then(stream => { video.srcObject = stream; })
    .catch(err => alert("Error accessing webcam: " + err));

  // Capture photo and send via EmailJS
  function captureAndSend() {
    context.drawImage(video, 0, 0, canvas.width, canvas.height);
    const imageData = canvas.toDataURL("image/png");

    const templateParams = {
      to_name: "Recipient",
      from_name: "Webcam",
      message: "Captured Photo Attached Below",
      photo_base64: imageData
    };

    emailjs.send("YOUR_SERVICE_ID", "YOUR_TEMPLATE_ID", templateParams)
      .then(response => {
        alert("✅ Email sent successfully!");
      })
      .catch(error => {
        console.error("Error:", error);
        alert("❌ Failed to send email.");
      });
  }
</script>

</body>
</html>

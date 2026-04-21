<!DOCTYPE html>
<html>
<head>
  <title>Send Email with EmailJS</title>
  <script type="text/javascript" src="https://cdn.emailjs.com/dist/email.min.js"></script>
  <script>
    (function(){
      emailjs.init("YOUR_PUBLIC_KEY");  // Replace with your EmailJS Public Key
    })();
  </script>
</head>
<body>

<h2>Contact Form</h2>
<form id="contact-form">
  <label>Name:</label><br>
  <input type="text" name="from_name" required><br><br>

  <label>Email:</label><br>
  <input type="email" name="from_email" required><br><br>

  <label>Message:</label><br>
  <textarea name="message" rows="5" required></textarea><br><br>

  <button type="submit">Send Email</button>
</form>

<script>
document.getElementById("contact-form").addEventListener("submit", function(event) {
  event.preventDefault();

  emailjs.sendForm("YOUR_SERVICE_ID", "YOUR_TEMPLATE_ID", this)
    .then(function(response) {
      alert("Email sent successfully!");
    }, function(error) {
      alert("Failed to send email. " + JSON.stringify(error));
    });
});
</script>

</body>
</html>

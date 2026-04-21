<script type="text/javascript" src="https://cdn.emailjs.com/dist/email.min.js"></script>
<script>
  emailjs.init("YOUR_USER_ID");

  function sendEmail() {
    emailjs.send("YOUR_SERVICE_ID", "YOUR_TEMPLATE_ID", {
      to_name: "Receiver",
      from_name: "Your Name",
      message: "This is a test message from EmailJS using JavaScript."
    }).then(function(response) {
      alert("Email sent successfully!", response.status, response.text);
    }, function(error) {
      alert("Failed to send email. Error: " + error);
    });
  }
</script>

<button onclick="sendEmail()">Send Email</button>

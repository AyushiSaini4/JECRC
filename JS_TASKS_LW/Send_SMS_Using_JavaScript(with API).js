<!DOCTYPE html>
<html>
<head><title>Send SMS</title></head>
<body>
  <h3>Send SMS</h3>
  <form id="smsForm">
    <label>Phone Number:</label><br>
    <input type="text" id="phone" placeholder="+919876543210"><br><br>
    <label>Message:</label><br>
    <textarea id="message" rows="4" cols="30"></textarea><br><br>
    <button type="submit">Send SMS</button>
  </form>

  <script>
    document.getElementById("smsForm").addEventListener("submit", function (e) {
      e.preventDefault();
      const phone = document.getElementById("phone").value;
      const message = document.getElementById("message").value;

      fetch("http://localhost:3000/send-sms", {
        method: "POST",
        headers: {
          "Content-Type": "application/json"
        },
        body: JSON.stringify({ phone, message })
      })
      .then(res => res.json())
      .then(data => alert(data.message))
      .catch(err => alert("Failed to send SMS: " + err));
    });
  </script>
</body>
</html>

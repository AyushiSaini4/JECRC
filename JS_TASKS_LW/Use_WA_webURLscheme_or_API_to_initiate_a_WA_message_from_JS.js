<button onclick="sendWhatsAppMessage()">Send WhatsApp Message</button>

<script>
  function sendWhatsAppMessage() {
    const phoneNumber = '919876543210'; // Replace with recipient's number
    const message = 'Hello, this is a message from my website!';
    const url = `https://wa.me/${phoneNumber}?text=${encodeURIComponent(message)}`;
    
    // Open WhatsApp chat
    window.open(url, '_blank');
  }
</script>

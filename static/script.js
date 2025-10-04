$(document).ready(function () {
  // Form validation on booking page
  $('#bookingForm').on('submit', function (e) {
    let isValid = true;

    // Clear previous error states
    $('.form-control, .form-select').removeClass('is-invalid');
    $('.invalid-feedback').text('');

    // Validate name
    const name = $('#name').val().trim();
    if (name === '') {
      showError('name', 'Name is required.');
      isValid = false;
    }

    // Validate email
    const email = $('#email').val().trim();
    const emailRegex = /^[^\s@]+@[^\s@]+\.[^\s@]+$/;
    if (email === '') {
      showError('email', 'Email is required.');
      isValid = false;
    } else if (!emailRegex.test(email)) {
      showError('email', 'Please enter a valid email address.');
      isValid = false;
    }

    // Validate event selection
    const event = $('#event').val();
    if (event === '') {
      showError('event', 'Please select an event.');
      isValid = false;
    }

    // Validate tickets
    const tickets = $('#tickets').val().trim();
    if (tickets === '') {
      showError('tickets', 'Number of tickets is required.');
      isValid = false;
    } else {
      const ticketsNum = parseInt(tickets, 10);
      if (isNaN(ticketsNum) || ticketsNum < 1 || ticketsNum > 10) {
        showError('tickets', 'Tickets must be between 1 and 10.');
        isValid = false;
      }
    }

    // Prevent form submission if invalid
    if (!isValid) {
      e.preventDefault();
    }
  });

  // Helper function to show error messages
  function showError(fieldId, message) {
    $('#' + fieldId).addClass('is-invalid');
    $('[data-for="' + fieldId + '"]').text(message);
  }

  // Fade-in effect for success page
  if ($('.fade-in').length) {
    $('.fade-in').hide().fadeIn(600);
  }

  // Optional: Add smooth scroll behavior
  $('a[href^="#"]').on('click', function (e) {
    e.preventDefault();
    const target = $(this.getAttribute('href'));
    if (target.length) {
      $('html, body').animate(
        {
          scrollTop: target.offset().top - 70,
        },
        500
      );
    }
  });
});

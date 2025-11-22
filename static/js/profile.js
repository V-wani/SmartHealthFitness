// Toggle Profile Panel visibility
document.getElementById('profileBtn').addEventListener('click', function() {
  document.getElementById('profilePanel').classList.toggle('active');
});

// Logout handler (Flask endpoint)
function logoutUser() {
  window.location.href = "/logout";
}

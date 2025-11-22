// Initialize Firebase
const firebaseConfig = {
    apiKey: "AIzaSyAJVIxarMnpK73EIrpGVe7nDAR6kwQF8jI",
    authDomain: "smarthealthfitness-ca3e5.firebaseapp.com",
    projectId: "smarthealthfitness-ca3e5",
    storageBucket: "smarthealthfitness-ca3e5.firebasestorage.app",
    messagingSenderId: "523863950899",
    appId: "1:523863950899:web:83f109396e0a87e393c546",
    measurementId: "G-1LB603FRHS"
};

firebase.initializeApp(firebaseConfig);

// ---------- Register ----------
async function registerUser() {
  const name = document.getElementById('reg_name').value;
  const email = document.getElementById('reg_email').value;
  const password = document.getElementById('reg_password').value;
  const role = document.getElementById('reg_role').value;

  try {
    const userCredential = await firebase.auth().createUserWithEmailAndPassword(email, password);
    const user = userCredential.user;

    await firebase.firestore().collection("users").doc(user.uid).set({
      name,
      email,
      role,
      created_at: new Date()
    });

    alert("Registration successful! Please log in.");
    window.location.href = "/login";
  } catch (error) {
    alert(error.message);
  }
}

// ---------- Login ----------
async function loginUser() {
  const email = document.getElementById('login_email').value;
  const password = document.getElementById('login_password').value;

  try {
    await firebase.auth().signInWithEmailAndPassword(email, password);
    alert("Login successful!");
    window.location.href = "/profile";
  } catch (error) {
    alert(error.message);
  }
}

// ---------- Logout ----------
async function logoutUser() {
  await firebase.auth().signOut();
  alert("Logged out successfully.");
  window.location.href = "/";
}

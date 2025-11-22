// ========== BMI CALCULATOR ==========
document.getElementById("bmiForm").addEventListener("submit", function (e) {
    e.preventDefault();
    const weight = parseFloat(document.getElementById("bmiWeight").value);
    const height = parseFloat(document.getElementById("bmiHeight").value) / 100;

    if (!weight || !height) return alert("⚠️ Please enter valid weight and height!");

    const bmi = (weight / (height * height)).toFixed(2);
    let category = "";

    if (bmi < 18.5) category = "Underweight";
    else if (bmi < 24.9) category = "Normal weight";
    else if (bmi < 29.9) category = "Overweight";
    else category = "Obese";

    document.getElementById("bmiValue").innerText = bmi;
    document.getElementById("bmiCategory").innerText = category;
    document.getElementById("bmiResult").style.display = "block";
});


// ========== BMR CALCULATOR ==========
document.getElementById("bmrForm").addEventListener("submit", function (e) {
    e.preventDefault();
    const w = parseFloat(document.getElementById("bmrWeight").value);
    const h = parseFloat(document.getElementById("bmrHeight").value);
    const a = parseFloat(document.getElementById("bmrAge").value);
    const g = document.getElementById("bmrGender").value;

    if (!w || !h || !a) return alert("⚠️ Please fill all fields!");

    const bmr = g === "male"
        ? 88.362 + (13.397 * w) + (4.799 * h) - (5.677 * a)
        : 447.593 + (9.247 * w) + (3.098 * h) - (4.330 * a);

    document.getElementById("bmrValue").innerText = bmr.toFixed(2);
    document.getElementById("bmrResult").style.display = "block";
});


// ========== CALORIE NEEDS CALCULATOR ==========
document.getElementById("calorieForm").addEventListener("submit", function (e) {
    e.preventDefault();
    const w = parseFloat(document.getElementById("calorieWeight").value);
    const h = parseFloat(document.getElementById("calorieHeight").value);
    const a = parseFloat(document.getElementById("calorieAge").value);
    const g = document.getElementById("calorieGender").value;
    const activity = document.getElementById("calorieActivity").value;

    if (!w || !h || !a) return alert("⚠️ Please fill all fields!");

    let bmr = g === "male"
        ? 88.362 + (13.397 * w) + (4.799 * h) - (5.677 * a)
        : 447.593 + (9.247 * w) + (3.098 * h) - (4.330 * a);

    const activityMultipliers = {
        sedentary: 1.2,
        light: 1.375,
        moderate: 1.55,
        active: 1.725,
        very_active: 1.9
    };

    const totalCalories = bmr * activityMultipliers[activity];

    document.getElementById("calorieValue").innerText = totalCalories.toFixed(0);
    document.getElementById("calorieResult").style.display = "block";
});


// ========== BODY FAT CALCULATOR ==========
document.getElementById("bodyfatForm").addEventListener("submit", function (e) {
    e.preventDefault();
    const weight = parseFloat(document.getElementById("bodyfatWeight").value);
    const height = parseFloat(document.getElementById("bodyfatHeight").value);
    const age = parseFloat(document.getElementById("bodyfatAge").value);
    const gender = document.getElementById("bodyfatGender").value;

    if (!weight || !height || !age) return alert("⚠️ Please enter all fields!");

    // Simplified formula (based on BMI)
    const bmi = weight / ((height / 100) ** 2);
    const bodyFat = gender === "male"
        ? (1.20 * bmi) + (0.23 * age) - 16.2
        : (1.20 * bmi) + (0.23 * age) - 5.4;

    document.getElementById("bodyfatValue").innerText = bodyFat.toFixed(2);
    document.getElementById("bodyfatResult").style.display = "block";
});

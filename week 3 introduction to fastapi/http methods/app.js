const BASE_URL = "http://127.0.0.1:8000";

const loadAllBtn = document.getElementById("loadAllBtn");
const allStudentsContainer = document.getElementById("allStudentsContainer");

const loadOneBtn = document.getElementById("loadOneBtn");
const studentIdInput = document.getElementById("studentIdInput");
const singleStudentContainer = document.getElementById("singleStudentContainer");

// ১. সব স্টুডেন্টের ডাটা আনা ও forEach দিয়ে দেখানো
loadAllBtn.addEventListener("click", () => {
  allStudentsContainer.innerHTML = "লোড হচ্ছে...";

  fetch(`${BASE_URL}/view`)
    .then((res) => {
      if (!res.ok) {
        throw new Error(`HTTP Error: ${res.status}`);
      }
      return res.json();
    })
    .then((data) => {
      allStudentsContainer.innerHTML = "";

      Object.keys(data).forEach((key) => {
        const student = data[key];
        const div = document.createElement("div");
        div.innerHTML = `
          <p><strong>ID:</strong> ${key} | <strong>নাম:</strong> ${student.name} | <strong>রোল:</strong> ${student.roll}</p>
          <hr />
        `;
        allStudentsContainer.appendChild(div);
      });
    })
    .catch((err) => {
      allStudentsContainer.innerHTML = `সমস্যা হয়েছে: ${err.message}`;
    });
});

// ২. নির্দিষ্ট একজন স্টুডেন্টের ডাটা আনা
loadOneBtn.addEventListener("click", () => {
  const id = studentIdInput.value.trim();
  if (!id) {
    singleStudentContainer.innerHTML = "আগে ID দিন।";
    return;
  }

  singleStudentContainer.innerHTML = "খোঁজা হচ্ছে...";

  fetch(`${BASE_URL}/view/${encodeURIComponent(id)}`)
    .then(async (res) => {
      const data = await res.json();
      if (!res.ok) {
        // FastAPI এর HTTPException ('student not found') এখানে ধরা পড়বে
        throw new Error(data.detail || `Error ${res.status}`);
      }
      return data;
    })
    .then((student) => {
      singleStudentContainer.innerHTML = `
        <p><strong>নাম:</strong> ${student.name}</p>
        <p><strong>রোল:</strong> ${student.roll}</p>
        <p><strong>ক্লাস:</strong> ${student.class}</p>
      `;
    })
    .catch((err) => {
      singleStudentContainer.innerHTML = `পাওয়া যায়নি: ${err.message}`;
    });
});
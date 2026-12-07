const API_URL = "http://127.0.0.1:8000";

async function request(path, options = {}) {
  const response = await fetch(`${API_URL}${path}`, options);
  if (!response.ok) {
    throw new Error(`Error ${response.status} en ${path}`);
  }
  return response;
}

function toFrontendLesson(lesson) {
  return {
    ...lesson,
    desc: lesson.description,
    q: lesson.question,
    explain: lesson.explanation,
  };
}

export async function getLessons() {
  const response = await request("/lessons");
  const lessons = await response.json();
  return lessons.map(toFrontendLesson);
}

export async function getProgress() {
  const response = await request("/progress");
  const data = await response.json();
  return data.completed;
}

export async function markCompleted(lessonId) {
  await request(`/progress/${lessonId}`, { method: "PUT" });
}

export async function unmarkCompleted(lessonId) {
  await request(`/progress/${lessonId}`, { method: "DELETE" });
}
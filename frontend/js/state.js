import { getProgress, markCompleted, unmarkCompleted } from "./api.js";

let completedIds = [];
let selectedLanguage = 0;

export async function loadProgress() {
  completedIds = await getProgress();
}

export function isCompleted(index) {
  return completedIds.includes(index + 1);
}

export function getCompletedCount() {
  return completedIds.length;
}

export async function toggleCompleted(index) {
  const lessonId = index + 1;
  if (isCompleted(index)) {
    await unmarkCompleted(lessonId);
    completedIds = completedIds.filter((id) => id !== lessonId);
  } else {
    await markCompleted(lessonId);
    completedIds = [...completedIds, lessonId];
  }
}

export function getLanguage() {
  return selectedLanguage;
}

export function setLanguage(index) {
  selectedLanguage = index;
}
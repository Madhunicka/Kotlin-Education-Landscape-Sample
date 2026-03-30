function isRelevant(text) {
  const keywords = [
    "kotlin",
    "android",
    "mobile",
    "jetpack",
    "firebase",
    "app"
  ];

  return keywords.some(k => text.toLowerCase().includes(k));
}

function detectLevel(text) {
  text = text.toLowerCase();

  if (text.includes("beginner")) return "Beginner";
  if (text.includes("intermediate")) return "Intermediate";
  if (text.includes("advanced")) return "Advanced";

  return "Unknown";
}

module.exports = { isRelevant, detectLevel };
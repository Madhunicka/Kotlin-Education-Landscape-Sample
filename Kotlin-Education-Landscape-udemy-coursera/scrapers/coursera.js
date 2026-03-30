const { isRelevant } = require("../utils/filters");

async function scrapeCoursera(page, searchTerms) {
  let courses = [];

  for (let term of searchTerms) {
    console.log("Coursera:", term);

    await page.goto(
      `https://www.coursera.org/search?query=${term}`,
      { waitUntil: "domcontentloaded", timeout: 60000 }
    );

    await page.waitForSelector("a[href*='/learn/']");

    const results = await page.evaluate(() => {
      let data = [];

      document.querySelectorAll("a[href*='/learn/']").forEach(el => {
        const title = el.innerText;
        const link =
          "https://www.coursera.org" + el.getAttribute("href");

      
        const card = el.closest('[data-testid="card"]') || el.closest('.card') || el.closest('.rc-CourseCard') || el.parentElement;
        let levelText = 'Unknown';
        if (card) {
         
          const allText = card.innerText.toLowerCase();
          if (allText.includes('beginner')) {
            levelText = 'Beginner';
          } else if (allText.includes('intermediate')) {
            levelText = 'Intermediate';
          } else if (allText.includes('advanced')) {
            levelText = 'Advanced';
          }
        }

        if (title && link) {
          data.push({ title, link });
        }
      });

      return data;
    });

    for (let r of results) {
      if (!isRelevant(r.title)) continue;

      courses.push({
        platform: "Coursera",
        course_name: r.title,
        mode: "Online",
        department: "Software Development",
        certificate: true,
        link: r.link
      });
    }
  }

  return courses;
}

module.exports = scrapeCoursera;
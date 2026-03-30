const { isRelevant } = require("../utils/filters");

async function scrapeUdemy(page, searchTerms) {
  let courses = [];

  for (let term of searchTerms) {
    console.log("Udemy:", term);

    await page.goto(
      `https://www.udemy.com/courses/search/?q=${term}`,
      { waitUntil: "domcontentloaded", timeout: 60000 }
    );

    await page.waitForSelector("a[href*='/course/']");

    const results = await page.evaluate(() => {
      let data = [];

      document.querySelectorAll("a[href*='/course/']").forEach(el => {
        const title = el.innerText;
        const link = el.href;

        if (title && link) {
          data.push({ title, link });
        }
      });

      return data;
    });

    for (let r of results) {
      if (!isRelevant(r.title)) continue;

      courses.push({
        platform: "Udemy",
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

module.exports = scrapeUdemy;
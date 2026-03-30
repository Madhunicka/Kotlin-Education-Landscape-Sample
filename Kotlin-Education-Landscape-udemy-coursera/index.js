const { launchBrowser } = require("./utils/browser");
const searchTerms = require("./config/searchTerms");

const scrapeUdemy = require("./scrapers/udemy");
const scrapeCoursera = require("./scrapers/coursera");

const { saveToFile } = require("./utils/saver");

(async () => {
  const browser = await launchBrowser();
  const page = await browser.newPage();

  try {
    console.log("Starting Udemy scraping...");
    const udemy = await scrapeUdemy(page, searchTerms);
    saveToFile(udemy, 'udemy.csv');
    console.log("Udemy scraping completed.\n");

    console.log("Starting Coursera scraping...");
    const coursera = await scrapeCoursera(page, searchTerms);
    saveToFile(coursera, 'coursera.csv');
    console.log("Coursera scraping completed.\n");

  } catch (err) {
    console.error("Error:", err);
  }

  await browser.close();
})();
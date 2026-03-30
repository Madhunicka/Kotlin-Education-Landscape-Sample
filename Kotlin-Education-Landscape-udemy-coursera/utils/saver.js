const fs = require("fs");

function saveToFile(data, filename = "courses.json") {

  const dir = "output";
  if (!fs.existsSync(dir)) {
    fs.mkdirSync(dir);
  }

  if (filename.endsWith('.csv')) {
    // Save as CSV
    if (data.length === 0) {
      console.log(`No data to save for ${filename}`);
      return;
    }

    const headers = Object.keys(data[0]).join(',');
    const rows = data.map(obj => 
      Object.values(obj).map(val => `"${String(val).replace(/"/g, '""')}"`).join(',')
    );
    const csv = [headers, ...rows].join('\n');

    fs.writeFileSync(`${dir}/${filename}`, csv);
  } else {
    // Save as JSON
    fs.writeFileSync(`${dir}/${filename}`, JSON.stringify(data, null, 2));
  }

  console.log(`✅ Saved ${data.length} courses to ${dir}/${filename}`);
}

module.exports = { saveToFile };
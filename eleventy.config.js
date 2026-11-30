module.exports = function (eleventyConfig) {
  eleventyConfig.addPassthroughCopy({ "src/assets/img": "assets/img" });
  eleventyConfig.addPassthroughCopy({ "src/assets/js": "assets/js" });
  eleventyConfig.addPassthroughCopy({ "src/assets/uploads": "assets/uploads" });
  eleventyConfig.addPassthroughCopy({ "src/admin/config.yml": "admin/config.yml" });

  // 스마트스토어 링크에 유입 추적용 NT 파라미터를 붙입니다 (비즈어드바이저 > 마케팅분석에서 확인).
  eleventyConfig.addFilter("track", (url, detail) => {
    if (!url || !url.includes("smartstore.naver.com")) return url;
    const sep = url.includes("?") ? "&" : "?";
    return `${url}${sep}nt_source=homepage&nt_medium=website&nt_detail=${encodeURIComponent(detail || "main")}`;
  });

  const toDate = (d) => (d instanceof Date ? d : new Date(d));
  eleventyConfig.addFilter("dateKo", (d) => {
    const x = toDate(d);
    return `${x.getFullYear()}.${String(x.getMonth() + 1).padStart(2, "0")}.${String(x.getDate()).padStart(2, "0")}`;
  });
  eleventyConfig.addFilter("isoDate", (d) => toDate(d).toISOString().slice(0, 10));
  eleventyConfig.addFilter("json", (v) => JSON.stringify(v));
  eleventyConfig.addFilter("limit", (arr, n) => (arr || []).slice(0, n));
  eleventyConfig.addFilter("findHerb", (items, id) => items.find((h) => h.id === id) || items[0]);
  eleventyConfig.addFilter("countCat", (items, cat) => items.filter((h) => h.categories.includes(cat)).length);

  eleventyConfig.addCollection("news", (api) =>
    api.getFilteredByGlob("src/news/posts/*.md").sort((a, b) => b.date - a.date)
  );

  return {
    dir: { input: "src", includes: "_includes", data: "_data", output: "_site" },
    markdownTemplateEngine: "njk",
    htmlTemplateEngine: "njk"
  };
};

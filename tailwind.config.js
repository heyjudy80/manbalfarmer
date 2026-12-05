module.exports = {
  content: ["./src/**/*.{njk,md,html,js,json}"],
  theme: {
    extend: {
      colors: {
        cream: '#FAF8F3', sand: '#F2EDE3', forest: '#1E3A2F', sage: '#4A7C59',
        moss: '#2D5242', earth: '#6B5A4C',
        harvest: '#A16207',
        harvestdark: '#854D0E', line: '#E5DFD3'
      },
      fontFamily: { sans: ['"Noto Sans KR"', 'Inter', 'sans-serif'] }
    }
  },
  plugins: []
};

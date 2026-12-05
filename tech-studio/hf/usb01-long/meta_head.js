const META = __META__;
const isDark = (t) => META.dark.some(([a, b]) => t >= a && t < b);
const isCard = (t) => META.cards.some(([a, b]) => t >= a && t < b);

document.addEventListener("DOMContentLoaded", () => {
  document.body.classList.add("js");

  const revealElements = document.querySelectorAll(".reveal");
  const observer = new IntersectionObserver(
    (entries, instance) => {
      entries.forEach((entry) => {
        if (!entry.isIntersecting) return;
        entry.target.classList.add("is-visible");
        instance.unobserve(entry.target);
      });
    },
    {
      threshold: 0.16,
      rootMargin: "0px 0px -8% 0px"
    }
  );

  revealElements.forEach((element) => {
    const delay = Number(element.dataset.delay);
    if (!Number.isNaN(delay) && delay > 0) {
      element.style.transitionDelay = `${delay}ms`;
    }
    observer.observe(element);
  });

  const faqItems = document.querySelectorAll(".faq-item");
  faqItems.forEach((item) => {
    item.addEventListener("toggle", () => {
      if (!item.open) return;
      faqItems.forEach((other) => {
        if (other !== item) other.open = false;
      });
    });
  });
});

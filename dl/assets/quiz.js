/* quiz.js — instant-feedback multiple choice for the Deep Learning lessons.
 *
 * Markup:
 *   <div class="quiz" data-answer="2" data-why="Because ...">
 *     <p class="quiz__q">Question?</p>
 *     <div class="quiz__opts">
 *       <button class="quiz__opt">First</button>
 *       <button class="quiz__opt">Second</button>
 *       <button class="quiz__opt">Third</button>
 *     </div>
 *     <p class="quiz__feedback" aria-live="polite"></p>
 *   </div>
 *
 * data-answer is the zero-based index of the correct option.
 * A wrong option is disabled and can not be picked twice.
 * The feedback line is announced to screen readers.
 */
(function () {
  "use strict";

  function setup(quiz) {
    var options = Array.prototype.slice.call(quiz.querySelectorAll(".quiz__opt"));
    var feedback = quiz.querySelector(".quiz__feedback");
    var answer = parseInt(quiz.getAttribute("data-answer"), 10);
    var why = quiz.getAttribute("data-why") || "Correct.";
    var solved = false;

    if (!options.length || isNaN(answer)) return;

    quiz.setAttribute("data-state", "open");

    options.forEach(function (button, index) {
      button.addEventListener("click", function () {
        if (solved) return;

        if (index === answer) {
          solved = true;
          button.classList.add("is-correct");
          quiz.setAttribute("data-state", "done");
          if (feedback) {
            feedback.textContent = why;
            feedback.className = "quiz__feedback is-correct";
          }
          return;
        }

        button.classList.add("is-wrong");
        button.disabled = true;
        if (feedback) {
          feedback.textContent = "Not this one. Read the question again and pick another.";
          feedback.className = "quiz__feedback is-wrong";
        }
      });
    });
  }

  function init(root) {
    Array.prototype.forEach.call(root.querySelectorAll(".quiz"), setup);
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", function () { init(document); });
  } else {
    init(document);
  }
})();

/* Print helper: a closed <details> prints as nothing in Chrome, because its content
 * is hidden in the shadow slot and cannot be revealed with CSS. Open every closed
 * block just before printing, then close it again afterwards. */
(function () {
  "use strict";

  window.addEventListener("beforeprint", function () {
    Array.prototype.forEach.call(document.querySelectorAll("details:not([open])"), function (d) {
      d.setAttribute("data-was-closed", "");
      d.open = true;
    });
  });

  window.addEventListener("afterprint", function () {
    Array.prototype.forEach.call(document.querySelectorAll("details[data-was-closed]"), function (d) {
      d.open = false;
      d.removeAttribute("data-was-closed");
    });
  });
})();

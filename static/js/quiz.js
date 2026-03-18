const LABELS = ['A', 'B', 'C', 'D'];
let currentIndex = 0;
let totalQuestions = 0;
let answered = false;
let currentQuestionId = null;

async function loadQuestion(index) {
    answered = false;
    const loading = document.getElementById('loading');
    const content = document.getElementById('question-content');
    const nextBtn = document.getElementById('next-btn');
    const explanationBox = document.getElementById('explanation-box');

    loading.style.display = 'flex';
    content.style.display = 'none';
    nextBtn.style.display = 'none';
    explanationBox.style.display = 'none';

    try {
        const res = await fetch(`/api/question/${index}`);
        const data = await res.json();

        if (data.done) {
            window.location.href = '/results';
            return;
        }

        totalQuestions = data.total;
        currentQuestionId = data.id;

        const pct = ((index) / totalQuestions) * 100;
        document.getElementById('progress-bar').style.width = pct + '%';
        document.getElementById('q-current').textContent = index + 1;
        document.getElementById('q-total').textContent = totalQuestions;

        const badge = document.getElementById('difficulty-badge');
        badge.textContent = data.difficulty.charAt(0).toUpperCase() + data.difficulty.slice(1);
        badge.className = `diff-badge ${data.difficulty}`;

        document.getElementById('question-text').textContent = data.question;

        const grid = document.getElementById('options-grid');
        grid.innerHTML = '';
        data.options.forEach((opt, i) => {
            const btn = document.createElement('button');
            btn.className = 'option-btn';
            btn.innerHTML = `<span class="option-label">${LABELS[i]}</span><span>${opt}</span>`;
            btn.addEventListener('click', () => submitAnswer(i, btn));
            grid.appendChild(btn);
        });

        loading.style.display = 'none';
        content.style.display = 'flex';
        content.style.flexDirection = 'column';
        content.style.opacity = '0';
        content.style.transform = 'translateY(12px)';
        content.style.transition = 'opacity 0.3s ease, transform 0.3s ease';
        requestAnimationFrame(() => {
            content.style.opacity = '1';
            content.style.transform = 'translateY(0)';
        });

    } catch (err) {
        console.error('Failed to load question:', err);
    }
}

async function submitAnswer(answerIndex, clickedBtn) {
    if (answered) return;
    answered = true;

    const allBtns = document.querySelectorAll('.option-btn');
    allBtns.forEach(b => b.disabled = true);

    try {
        const res = await fetch('/api/answer', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify({ question_id: currentQuestionId, answer: answerIndex })
        });
        const data = await res.json();

        allBtns.forEach((btn, i) => {
            if (i === data.correct_answer) btn.classList.add('correct');
            else if (i === answerIndex && !data.correct) btn.classList.add('wrong');
        });

        document.getElementById('score-val').textContent = data.score;

        const expBox = document.getElementById('explanation-box');
        document.getElementById('explanation-text').textContent = data.explanation;
        expBox.style.display = 'flex';

        const nextBtn = document.getElementById('next-btn');
        const isLast = currentIndex + 1 >= totalQuestions;
        document.getElementById('next-label').textContent = isLast ? 'See Results' : 'Next Question';
        nextBtn.style.display = 'inline-flex';

    } catch (err) {
        console.error('Failed to submit answer:', err);
    }
}

document.addEventListener('DOMContentLoaded', () => {
    const totalEl = document.getElementById('q-total');
    totalQuestions = parseInt(totalEl.textContent) || 10;
    loadQuestion(0);

    document.getElementById('next-btn').addEventListener('click', () => {
        currentIndex++;
        if (currentIndex >= totalQuestions) {
            window.location.href = '/results';
        } else {
            loadQuestion(currentIndex);
        }
    });
});
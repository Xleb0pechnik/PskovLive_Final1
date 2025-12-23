// Улучшение отображения звезд в форме
document.addEventListener('DOMContentLoaded', function () {
    // Подсветка звезд при наведении
    const starInputs = document.querySelectorAll('.star-rating-form .form-check-input');
    const starLabels = document.querySelectorAll('.star-rating-form .star-label');

    starLabels.forEach(label => {
        label.addEventListener('mouseenter', function () {
            const input = this.previousElementSibling;
            const value = input.value;

            // Подсветка всех звезд до текущей
            starLabels.forEach((l, index) => {
                if (index < value) {
                    l.style.backgroundColor = '#fff3cd';
                    l.style.borderColor = '#ffc107';
                }
            });
        });

        label.addEventListener('mouseleave', function () {
            // Сброс подсветки
            starLabels.forEach(l => {
                const input = l.previousElementSibling;
                if (!input.checked) {
                    l.style.backgroundColor = '';
                    l.style.borderColor = '';
                }
            });
        });
    });

    // Сохранение выбранного значения
    starInputs.forEach(input => {
        input.addEventListener('change', function () {
            starLabels.forEach(l => {
                const inp = l.previousElementSibling;
                if (inp.checked) {
                    l.style.backgroundColor = '#e7f1ff';
                    l.style.borderColor = '#007bff';
                } else {
                    l.style.backgroundColor = '';
                    l.style.borderColor = '';
                }
            });
        });
    });

    // Инициализация отображения выбранного значения
    starInputs.forEach(input => {
        if (input.checked) {
            const label = input.nextElementSibling;
            label.style.backgroundColor = '#e7f1ff';
            label.style.borderColor = '#007bff';
        }
    });
});
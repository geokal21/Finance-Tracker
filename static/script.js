document.addEventListener ("DOMContentLoaded", () => {
    const income = parseFloat (document.getElementById("incomeValue").value);
    const expenses = parseFloat (document.getElementById("expenseValue").value);

    const ctx = document.getElementById("myChart");

    if (ctx) {
        new Chart (ctx, {
            type: 'doughnut',
            data: {
                labels: ['Income', 'Expense'],
                datasets: [{
                    data: [income, expenses],
                    borderWidth: 1
                }]
            }
        });
    }
});
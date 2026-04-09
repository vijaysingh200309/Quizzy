document.addEventListener('DOMContentLoaded', () => {
    // Upload Flow Interactions
    const dropZone = document.getElementById('dropZone');
    const fileInput = document.getElementById('fileInput');
    const fileNameDisplay = document.getElementById('fileName');
    const submitBtn = document.getElementById('submitBtn');
    const uploadForm = document.getElementById('uploadForm');
    const loader = document.getElementById('loader');

    if (dropZone && fileInput) {
        // Drag over visual feedback
        dropZone.addEventListener('dragover', (e) => {
            e.preventDefault();
            dropZone.classList.add('dragover');
        });

        dropZone.addEventListener('dragleave', () => {
            dropZone.classList.remove('dragover');
        });

        // Drop handling
        dropZone.addEventListener('drop', (e) => {
            e.preventDefault();
            dropZone.classList.remove('dragover');
            if (e.dataTransfer.files.length) {
                fileInput.files = e.dataTransfer.files;
                updateFileName();
            }
        });

        // Click to browse handling
        fileInput.addEventListener('change', updateFileName);

        function updateFileName() {
            if (fileInput.files.length > 0) {
                fileNameDisplay.textContent = fileInput.files[0].name;
                submitBtn.disabled = false;
            } else {
                fileNameDisplay.textContent = '';
                submitBtn.disabled = true;
            }
        }
        
        // Show loader on submit
        uploadForm.addEventListener('submit', () => {
            submitBtn.style.display = 'none';
            dropZone.style.display = 'none';
            loader.style.display = 'block';
        });
    }

    // Quiz Progress & Interactions
    const quizForm = document.getElementById('quizForm');
    const progressBar = document.getElementById('progressBar');
    
    if (quizForm && progressBar) {
        const optionLabels = quizForm.querySelectorAll('.option-label');
        const optionInputs = quizForm.querySelectorAll('input[type="radio"]');
        const totalQuestions = new Set([...optionInputs].map(input => input.name)).size;
        
        optionInputs.forEach(input => {
            input.addEventListener('change', (e) => {
                // Update styling for selected option
                const name = e.target.name;
                const siblings = quizForm.querySelectorAll(`input[name="${name}"]`);
                siblings.forEach(sibling => {
                    sibling.closest('.option-label').classList.remove('selected');
                });
                if(e.target.checked) {
                    e.target.closest('.option-label').classList.add('selected');
                }

                // Update progress bar
                const answeredQuestions = new Set([...quizForm.querySelectorAll('input[type="radio"]:checked')].map(input => input.name)).size;
                const progressPercentage = (answeredQuestions / totalQuestions) * 100;
                progressBar.style.width = `${progressPercentage}%`;
            });
        });
    }
    
    // Result Circle Animation
    const scoreCircle = document.querySelector('.score-circle');
    if (scoreCircle) {
        const percentageText = scoreCircle.querySelector('.percentage').textContent;
        const targetPercentage = parseFloat(percentageText.replace('%', ''));
        
        // Ensure starting point is 0
        scoreCircle.style.setProperty('--percentage', 0);
        
        // Animate up to the target
        setTimeout(() => {
            scoreCircle.style.transition = '--percentage 1.5s cubic-bezier(0.4, 0, 0.2, 1)';
            scoreCircle.style.setProperty('--percentage', targetPercentage);
        }, 100);
    }
});

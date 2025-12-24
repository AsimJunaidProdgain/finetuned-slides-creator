// API Base URL
const API_BASE = 'http://localhost:5002/api';

// State
let currentReport = null;
let currentSlides = [];
let currentSlideIndex = 0;
let pollingInterval = null;

// DOM Elements
const reportSelect = document.getElementById('report-select');
const generateBtn = document.getElementById('generate-btn');
const viewBtn = document.getElementById('view-btn');
const refreshBtn = document.getElementById('refresh-btn');
const reportInfo = document.getElementById('report-info');
const reportStatus = document.getElementById('report-status');
const reportSlides = document.getElementById('report-slides');
const progressSection = document.getElementById('progress-section');
const progressBar = document.getElementById('progress-bar');
const progressText = document.getElementById('progress-text');
const progressDetailsText = document.getElementById('progress-details-text');
const slidesContainer = document.getElementById('slides-container');
const statusDot = document.getElementById('status-indicator');
const statusText = document.getElementById('status-text');
const fullscreenModal = document.getElementById('fullscreen-modal');
const modalIframe = document.getElementById('modal-iframe');
const modalSlideNumber = document.getElementById('modal-slide-number');
const modalClose = document.getElementById('modal-close');
const modalOverlay = document.getElementById('modal-overlay');
const prevSlideBtn = document.getElementById('prev-slide');
const nextSlideBtn = document.getElementById('next-slide');

// Initialize
async function init() {
    await checkHealth();
    await loadReports();
    setupEventListeners();
}

// Check API Health
async function checkHealth() {
    try {
        const response = await fetch(`${API_BASE}/health`);
        const data = await response.json();

        statusDot.classList.add('connected');
        statusText.textContent = 'Connected';
        return true;
    } catch (error) {
        statusDot.classList.add('error');
        statusText.textContent = 'Disconnected';
        console.error('Health check failed:', error);
        return false;
    }
}

// Load Reports List
async function loadReports() {
    try {
        const response = await fetch(`${API_BASE}/reports`);
        const data = await response.json();

        reportSelect.innerHTML = '<option value="">-- Select a report --</option>';

        data.reports.forEach(report => {
            const option = document.createElement('option');
            option.value = report.name;
            option.textContent = `${report.name} ${report.generated ? '✓' : ''}`;
            option.dataset.generated = report.generated;
            option.dataset.slideCount = report.slide_count;
            reportSelect.appendChild(option);
        });

        reportSelect.disabled = false;

    } catch (error) {
        console.error('Failed to load reports:', error);
        reportSelect.innerHTML = '<option value="">Error loading reports</option>';
    }
}

// Setup Event Listeners
function setupEventListeners() {
    reportSelect.addEventListener('change', handleReportSelect);
    generateBtn.addEventListener('click', handleGenerate);
    viewBtn.addEventListener('click', handleViewSlides);
    refreshBtn.addEventListener('click', handleRefresh);
    modalClose.addEventListener('click', closeModal);
    modalOverlay.addEventListener('click', closeModal);
    prevSlideBtn.addEventListener('click', () => navigateSlide(-1));
    nextSlideBtn.addEventListener('click', () => navigateSlide(1));

    // Keyboard navigation
    document.addEventListener('keydown', (e) => {
        if (fullscreenModal.style.display !== 'none') {
            if (e.key === 'ArrowLeft') navigateSlide(-1);
            if (e.key === 'ArrowRight') navigateSlide(1);
            if (e.key === 'Escape') closeModal();
        }
    });
}

// Handle Report Selection
function handleReportSelect() {
    const selected = reportSelect.selectedOptions[0];
    if (!selected || !selected.value) {
        currentReport = null;
        reportInfo.style.display = 'none';
        generateBtn.disabled = true;
        viewBtn.disabled = true;
        return;
    }

    currentReport = {
        name: selected.value,
        generated: selected.dataset.generated === 'true',
        slideCount: parseInt(selected.dataset.slideCount) || 0
    };

    // Update UI
    reportInfo.style.display = 'block';
    reportStatus.textContent = currentReport.generated ? 'Generated ✓' : 'Not generated';
    reportStatus.style.color = currentReport.generated ? '#10b981' : '#f59e0b';
    reportSlides.textContent = currentReport.slideCount || 'None';

    generateBtn.disabled = false;
    viewBtn.disabled = !currentReport.generated;
}

// Handle Generate Button
async function handleGenerate() {
    if (!currentReport) return;

    try {
        generateBtn.disabled = true;
        viewBtn.disabled = true;

        // Start generation
        const response = await fetch(`${API_BASE}/generate/${currentReport.name}`, {
            method: 'POST'
        });
        const data = await response.json();

        if (data.error) {
            alert(`Error: ${data.error}`);
            generateBtn.disabled = false;
            return;
        }

        // Show progress section
        progressSection.style.display = 'block';
        progressBar.style.width = '0%';
        progressText.textContent = 'Starting generation...';

        // Start polling for progress
        startProgressPolling(data.job_id);

    } catch (error) {
        console.error('Generation failed:', error);
        alert('Failed to start generation');
        generateBtn.disabled = false;
    }
}

// Poll Progress
function startProgressPolling(jobId) {
    if (pollingInterval) {
        clearInterval(pollingInterval);
    }

    pollingInterval = setInterval(async () => {
        try {
            const response = await fetch(`${API_BASE}/progress/${jobId}`);
            const data = await response.json();

            // Update progress bar
            if (data.total > 0) {
                const percentage = (data.current / data.total) * 100;
                progressBar.style.width = `${percentage}%`;
                progressText.textContent = `Processing slide ${data.current} of ${data.total}`;
                progressDetailsText.textContent = `Last completed: Slide ${data.last_slide} | Parallel processing: 2 slides at a time`;
            }

            // Check if complete
            if (data.status === 'completed') {
                clearInterval(pollingInterval);
                pollingInterval = null;

                progressBar.style.width = '100%';
                progressText.textContent = 'Generation complete!';

                setTimeout(() => {
                    progressSection.style.display = 'none';
                    generateBtn.disabled = false;
                    viewBtn.disabled = false;

                    // Reload reports to update status
                    loadReports();

                    // Auto-load slides
                    handleViewSlides();
                }, 2000);
            }

            // Check if failed
            if (data.status === 'failed') {
                clearInterval(pollingInterval);
                pollingInterval = null;

                progressSection.style.display = 'none';
                alert(`Generation failed: ${data.error}`);
                generateBtn.disabled = false;
            }

        } catch (error) {
            console.error('Progress polling error:', error);
        }
    }, 2000); // Poll every 2 seconds
}

// Handle View Slides
async function handleViewSlides() {
    if (!currentReport || !currentReport.generated) return;

    try {
        const response = await fetch(`${API_BASE}/slides/${currentReport.name}`);
        const data = await response.json();

        if (data.error) {
            alert(`Error: ${data.error}`);
            return;
        }

        currentSlides = data.slides;
        renderSlides();

    } catch (error) {
        console.error('Failed to load slides:', error);
        alert('Failed to load slides');
    }
}

// Render Slides
function renderSlides() {
    if (currentSlides.length === 0) {
        slidesContainer.innerHTML = `
            <div class="empty-state">
                <div class="empty-icon">📑</div>
                <h2>No Slides Found</h2>
                <p>Generate slides first.</p>
            </div>
        `;
        return;
    }

    slidesContainer.innerHTML = '';

    currentSlides.forEach((slide, index) => {
        const slideItem = document.createElement('div');
        slideItem.className = 'slide-item';
        slideItem.innerHTML = `
            <div class="slide-header">
                <div class="slide-number">Slide ${slide.number} / ${currentSlides.length}</div>
                <div class="slide-actions">
                    <button class="slide-action-btn" onclick="openFullscreen(${index})">
                        🔍 Fullscreen
                    </button>
                </div>
            </div>
            <div class="slide-wrapper">
                <iframe src="${slide.path}" frameborder="0" scrolling="no"></iframe>
            </div>
        `;
        slidesContainer.appendChild(slideItem);
    });
}

// Open Fullscreen Modal
function openFullscreen(index) {
    currentSlideIndex = index;
    const slide = currentSlides[currentSlideIndex];

    modalIframe.src = slide.path;
    modalSlideNumber.textContent = `${slide.number} / ${currentSlides.length}`;

    prevSlideBtn.disabled = currentSlideIndex === 0;
    nextSlideBtn.disabled = currentSlideIndex === currentSlides.length - 1;

    fullscreenModal.style.display = 'block';
}

// Close Modal
function closeModal() {
    fullscreenModal.style.display = 'none';
    modalIframe.src = '';
}

// Navigate Slides in Modal
function navigateSlide(direction) {
    const newIndex = currentSlideIndex + direction;

    if (newIndex < 0 || newIndex >= currentSlides.length) return;

    currentSlideIndex = newIndex;
    const slide = currentSlides[currentSlideIndex];

    modalIframe.src = slide.path;
    modalSlideNumber.textContent = `${slide.number} / ${currentSlides.length}`;

    prevSlideBtn.disabled = currentSlideIndex === 0;
    nextSlideBtn.disabled = currentSlideIndex === currentSlides.length - 1;
}

// Handle Refresh
async function handleRefresh() {
    refreshBtn.disabled = true;
    await checkHealth();
    await loadReports();
    refreshBtn.disabled = false;
}

// Initialize on page load
document.addEventListener('DOMContentLoaded', init);

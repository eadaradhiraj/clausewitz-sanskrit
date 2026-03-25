document.addEventListener('DOMContentLoaded', () => {
    const container = document.querySelector('.grid-container');

    if (container) {
        container.addEventListener('click', function(e) {
            // Find the closest element with the class 'segment'
            const clickedSegment = e.target.closest('.segment');
            
            if (clickedSegment) {
                const segmentId = clickedSegment.getAttribute('data-segment-id');
                
                // 1. Remove highlight from ALL sentences
                document.querySelectorAll('.segment').forEach(el => {
                    el.classList.remove('active-segment');
                });

                // 2. Highlight all segments with this ID (English + Sanskrit)
                if (segmentId) {
                    const targets = document.querySelectorAll(`.segment[data-segment-id="${segmentId}"]`);
                    targets.forEach(el => {
                        el.classList.add('active-segment');
                    });
                }
            }
        });
    }
});
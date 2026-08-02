document.addEventListener('DOMContentLoaded', function () {
    const fileInput = document.getElementById('id_media_file');
    const fileText = document.querySelector('.file-upload-text');

    if (fileInput) {
        fileInput.addEventListener('change', function () {
            if (fileInput.files.length > 0) {
                fileText.textContent = fileInput.files[0].name;
            } else {
                fileText.textContent = 'Choose a file to upload';
            }
        });
    }
});
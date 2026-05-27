function PdfStudioView(runtime, element) {
    // Lưu
    $(element).find('#pdf-save-btn').on('click', function () {
        var displayName = $(element).find('#pdf-display-name').val();
        var pdfUrl = $(element).find('#pdf-url').val();

        var handlerUrl = runtime.handlerUrl(element, 'studio_submit');
        $.ajax({
            type: 'POST',
            url: handlerUrl,
            data: JSON.stringify({
                display_name: displayName,
                pdf_url: pdfUrl,
            }),
            contentType: 'application/json',
            success: function (response) {
                if (response.result === 'success') {
                    runtime.notify('save', { state: 'end' });
                } else {
                    runtime.notify('error', { msg: response.message || 'Lỗi lưu dữ liệu.' });
                }
            },
            error: function () {
                runtime.notify('error', { msg: 'Lỗi kết nối server.' });
            },
        });
    });

    // Hủy
    $(element).find('#pdf-cancel-btn').on('click', function () {
        runtime.notify('cancel', {});
    });
}

import pkg_resources
import json
from xblock.core import XBlock
from xblock.fields import Scope, String
from xblock.fragment import Fragment


class PdfXBlock(XBlock):
    """
    XBlock nhúng tài liệu PDF từ Google Drive public link.

    Dữ liệu:
      - display_name: tên hiển thị cho learner
      - pdf_url: Google Drive public link (hoặc bất kỳ URL embed PDF nào)

    Completion: passive (giống html, video, la_faq) — FE tự mark completion
    khi learner navigate đến unit chứa block này.
    """

    display_name = String(
        display_name="Display Name",
        help="Tên hiển thị cho học viên.",
        default="Tài liệu PDF",
        scope=Scope.settings,
    )

    pdf_url = String(
        display_name="PDF URL",
        help="Link Google Drive public hoặc URL trực tiếp đến file PDF.",
        default="",
        scope=Scope.settings,
    )

    # Passive block — không chấm điểm, completion do FE quản lý
    has_score = False
    icon_class = 'other'

    def resource_string(self, path):
        """Đọc file tài nguyên (HTML/JS/CSS)."""
        data = pkg_resources.resource_string(__name__, path)
        return data.decode("utf8")

    def student_view(self, context=None):
        """
        Dành cho LMS hoặc Studio Preview.
        PDF này được render hoàn toàn bằng FE 5173.
        """
        html = """
        <div style="padding: 20px; text-align: center; background: #f0f0f0; border-radius: 8px;">
            <h3>{display_name}</h3>
            <p><i>⚠️ Tài liệu PDF này được thiết kế để hiển thị trên App React Frontend.</i></p>
            <p>URL: <code>{pdf_url}</code></p>
            <p>Vui lòng xem trước trên hệ thống Frontend 5173.</p>
        </div>
        """.format(
            display_name=self.display_name,
            pdf_url=self.pdf_url or "(chưa cấu hình)",
        )
        return Fragment(html)

    def studio_view(self, context=None):
        """
        Giao diện CMS dành cho mentor nhập PDF URL.
        """
        html = self.resource_string("static/html/studio_view.html")
        frag = Fragment(html.format(
            display_name=self.display_name,
            pdf_url=self.pdf_url or "",
        ))
        frag.add_javascript(self.resource_string("static/js/studio_view.js"))
        frag.initialize_js('PdfStudioView')
        return frag

    @XBlock.json_handler
    def studio_submit(self, data, suffix=''):
        """
        Tiếp nhận Data từ Studio / frontend-shell và lưu vào MongoDB.
        """
        display_name = data.get('display_name')
        if display_name is not None:
            self.display_name = display_name

        pdf_url = data.get('pdf_url')
        if pdf_url is not None:
            self.pdf_url = pdf_url.strip()

        return {"result": "success"}

    def student_view_data(self, context=None):
        """
        Output cho API /api/courses/v1/blocks/ (Sử dụng bởi FE React).
        """
        return {
            "display_name": self.display_name,
            "pdf_url": self.pdf_url or "",
        }

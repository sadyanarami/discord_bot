from html2image import Html2Image
from parser import parser


class CreateImage():

    @staticmethod()
    def tskshtml_to_img(num):
        tskshtml = parser()
        hti = Html2Image()
        html = tskshtml[num]
        css = 'body {background: white;}'
        hti.screenshot(html_str=html, css_str=css, save_as='task.png')

import json
import lxml.html
from oauth_echo_client import OAuthEchoClient

class TwishortAPI(OAuthEchoClient):

	def __init__(self, base_url='http://api.twishort.com/1.1', callback_url = 'https://api.twitter.com/1.1/account/verify_credentials.json', oauth_realm='http://api.twitter.com', *args, **kwargs):
		super(TwishortAPI, self).__init__(base_url=base_url, callback_url=callback_url, oauth_realm=oauth_realm, *args, **kwargs)

	def post_status(self, text="", media=False):
		data = {'text': text, 'api_key': self.API_key, 'media':media}
		return json.loads(self.post(self.API_url('post.json'), data=data))

	def API_url(self, endpoint):
		return '%s/%s' % (self.base_url, endpoint)

	def get_text(self, url):
		html = self.session.get(url).text
		tree = lxml.html.fromstring(html)
		text = tree.get_element_by_id('maincontent').text_content()
		return text.strip()


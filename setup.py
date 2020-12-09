from setuptools import setup

__version__ = 0.2
__doc__ = """Interface to twishort.com API"""

setup(
 name = 'twishort',
 version = __version__,
 description = __doc__,
 py_modules = ['twishort'],
 install_requires = [
  'oauth_echo_client',
  'lxml',
 ],
 classifiers = [
  'Development Status :: 3 - Alpha',
  'Intended Audience :: Developers',
  'Programming Language :: Python',
  'Topic :: Software Development :: Libraries',
 ],
)

from setuptools import setup

package_name = 'my_first_py_pkg'

setup(
    name=package_name,
    version='0.0.0',
    packages=[package_name],
    install_requires=['setuptools'],
    zip_safe=True,
    maintainer='Yasmeen',
    maintainer_email='yasmeen@example.com',
    description='Minimal ROS2 Python package',
    license='Apache-2.0',
    tests_require=['pytest'],
    entry_points={
        'console_scripts': [
            'test_node = my_first_py_pkg.my_first_node:main',
        ],
    },
)

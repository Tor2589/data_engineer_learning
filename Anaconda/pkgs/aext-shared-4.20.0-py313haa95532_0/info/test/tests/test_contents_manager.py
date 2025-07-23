import os
import shutil
import typing
import unittest
from unittest import mock

from tornado import web

from aext_shared.contents_manager import ANACONDA_PROJECTS_DIR, AnacondaContentsManager

TEST_ANACONDA_PROJECTS_DIR = "anaconda_projects"


class TestAnacondaContentsManager(unittest.IsolatedAsyncioTestCase):
    test_model: typing.ClassVar = {"type": "file", "content": "Test file content.", "format": "text"}

    def setUp(self) -> None:
        current_file_path = os.path.realpath(__file__)
        current_directory = os.path.dirname(current_file_path)
        anaconda_projects_dir = os.path.join(current_directory, "test_assets", TEST_ANACONDA_PROJECTS_DIR)

        os.makedirs(anaconda_projects_dir, exist_ok=True)

        anaconda_projects_test_file = os.path.join(anaconda_projects_dir, "test_file.txt")
        with open(anaconda_projects_test_file, "w") as file_:
            file_.write("This is an anaconda projects test file.")

        os.chdir(os.path.join(current_directory, "test_assets"))
        return super().setUp()

    def tearDown(self) -> None:
        current_file_path = os.path.realpath(__file__)
        current_directory = os.path.dirname(current_file_path)
        os.chdir(current_directory)

        anaconda_projects_dir = os.path.join(current_directory, "test_assets", TEST_ANACONDA_PROJECTS_DIR)
        shutil.rmtree(anaconda_projects_dir, ignore_errors=True)
        return super().tearDown()

    @mock.patch("aext_shared.contents_manager.ANACONDA_PROJECTS_DIR", TEST_ANACONDA_PROJECTS_DIR)
    async def test_hide_anaconda_projects_dir_success(self):
        contents_manager = AnacondaContentsManager()

        result = await contents_manager.get("")
        contents = result.get("content")

        assert len(contents) == 2
        content_names = [content.get("name") for content in contents]
        assert "sentry_event.py" in content_names
        assert "test_file.txt" in content_names

    @mock.patch("aext_shared.contents_manager.ANACONDA_PROJECTS_DIR", None)
    async def test_hide_anaconda_projects_dir_fail(self):
        contents_manager = AnacondaContentsManager()
        result = await contents_manager.get("")
        contents = result.get("content")

        assert len(contents) == 3

    @mock.patch("aext_shared.contents_manager.ANACONDA_PROJECTS_DIR", TEST_ANACONDA_PROJECTS_DIR)
    async def test_save_success(self):
        try:
            contents_manager = AnacondaContentsManager()
            test_file_path = "./another_test_file.txt"
            await contents_manager.save(self.test_model, path=test_file_path)
        except Exception:
            self.fail("AnacondaContentsManager().save raised an exception")
        finally:
            try:
                os.remove(test_file_path)
            except OSError:
                pass

    @mock.patch("aext_shared.contents_manager.ANACONDA_PROJECTS_DIR", TEST_ANACONDA_PROJECTS_DIR)
    async def test_save_fail_anaconda_projects_dir(self):
        with self.assertRaises(web.HTTPError):
            contents_manager = AnacondaContentsManager()
            dir_path = TEST_ANACONDA_PROJECTS_DIR
            await contents_manager.save(self.test_model, path=dir_path)

    @mock.patch("aext_shared.contents_manager.ANACONDA_PROJECTS_DIR", TEST_ANACONDA_PROJECTS_DIR)
    async def test_rename_success(self):
        contents_manager = AnacondaContentsManager()

        test_file_path = "./another_test_file.txt"
        await contents_manager.save(self.test_model, path=test_file_path)

        try:
            old_path = test_file_path
            new_path = "./renamed_test_file.txt"
            await contents_manager.rename(old_path, new_path)
        except Exception:
            self.fail("AnacondaContentsManager().rename_file raised an exception")
        finally:
            try:
                os.remove(old_path)
            except OSError:
                pass

            try:
                os.remove(new_path)
            except OSError:
                pass

    @mock.patch("aext_shared.contents_manager.ANACONDA_PROJECTS_DIR", TEST_ANACONDA_PROJECTS_DIR)
    async def test_rename_fail_anaconda_projects_dir(self):
        with self.assertRaises(web.HTTPError):
            contents_manager = AnacondaContentsManager()
            old_path = TEST_ANACONDA_PROJECTS_DIR
            new_path = f"renamed_{TEST_ANACONDA_PROJECTS_DIR}"
            await contents_manager.rename(old_path, new_path)

    @mock.patch("aext_shared.contents_manager.ANACONDA_PROJECTS_DIR", TEST_ANACONDA_PROJECTS_DIR)
    async def test_delete_success(self):
        contents_manager = AnacondaContentsManager()

        test_file_path = "./another_test_file.txt"
        await contents_manager.save(self.test_model, path=test_file_path)

        try:
            await contents_manager.delete_file(test_file_path)
        except Exception:
            self.fail("AnacondaContentsManager().delete_file raised an exception")
        finally:
            try:
                os.remove(test_file_path)
            except OSError:
                pass

    @mock.patch("aext_shared.contents_manager.ANACONDA_PROJECTS_DIR", TEST_ANACONDA_PROJECTS_DIR)
    async def test_delete_fail_anaconda_projects_dir(self):
        with self.assertRaises(web.HTTPError):
            contents_manager = AnacondaContentsManager()
            await contents_manager.delete(TEST_ANACONDA_PROJECTS_DIR)

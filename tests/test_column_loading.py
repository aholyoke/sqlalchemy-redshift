from unittest import TestCase

from packaging.version import Version
import sqlalchemy as sa
from sqlalchemy.types import VARCHAR

from sqlalchemy_redshift.dialect import RedshiftDialect_redshift_connector

sa_version = Version(sa.__version__)


class TestColumnReflection(TestCase):
    def test_varchar_with_redshift_connector(self):
        """
        Test varchar column type reflection with redshift_connector dialect
        """
        dialect = RedshiftDialect_redshift_connector()

        varchar_no_length_info = dialect._get_column_info(
            name='Varchar Column',
            format_type='character varying',
            default=None,
            notnull=False,
            domains={},
            enums=[],
            schema='default',
            comment='test column',
            generated=None,
            identity=None
        )
        assert isinstance(varchar_no_length_info['type'], VARCHAR)

        varchar_with_length_info = dialect._get_column_info(
            name='character column',
            format_type='character varying(30)',
            default=None,
            notnull=False,
            domains={},
            enums=[],
            schema='default',
            comment='test column',
            generated=None,
            identity=None
        )
        assert isinstance(varchar_with_length_info['type'], VARCHAR)

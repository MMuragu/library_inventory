# Copyright (c) 2026, Mary Muragu and contributors
# For license information, please see license.txt

# import frappe
from frappe.model.document import Document


class Book(Document):
	# begin: auto-generated types
	# This code is auto-generated. Do not modify anything in this block.

	from typing import TYPE_CHECKING

	if TYPE_CHECKING:
		from frappe.types import DF

		author: DF.Data
		book_title: DF.Data
		category: DF.Literal["Maths", "English", "Kiswahili"]
		isbn: DF.Data
		naming_series: DF.Literal["BOOK-.###"]
		total_copies: DF.Int
	# end: auto-generated types

	_DOCTYPE_NAME = "Book"

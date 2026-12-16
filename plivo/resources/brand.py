# -*- coding: utf-8 -*-
from plivo.utils.validators import *

from ..base import ListResponseObject, PlivoResource, PlivoResourceInterface
from ..exceptions import *
from ..utils import *

class Brand(PlivoResource):
    _name = 'Brand'
    _identifier_string = 'brand_id'

class Brand(PlivoResourceInterface):
    _resource_type = Brand

    @validate_args(brand_id=[of_type(six.text_type)])
    def get(self, brand_id):
        return self.client.request(
            'GET', ('10dlc','Brand', brand_id), response_type=None)
            
    @validate_args(
        type=[optional(of_type(six.text_type))],
        status=[optional(of_type(six.text_type))],
        limit=[optional(of_type(*six.integer_types))],
        offset=[
            optional(
                all_of(
                    of_type(*six.integer_types),
                    check(lambda offset: 0 <= offset, '0 <= offset')))
        ],
        authplus_status=[optional(of_type(six.text_type))])
    def list(self, type=None, status=None, 
                limit=None, offset=None, authplus_status=None):
        return self.client.request(
            'GET', ('10dlc', 'Brand', ),
            to_param_dict(self.list, locals()),
            response_type=None,
            objects_type=None)
    
    @validate_args(
        brand_alias=[required(of_type(six.text_type))],
        brand_type=[optional(of_type(six.text_type), is_in(('STANDARD','STARTER')))],
        profile_uuid=[required(of_type(six.text_type))],
        secondary_vetting=[optional(of_type_exact(bool))],
        business_contact_email=[optional(of_type(six.text_type))],
        url=[optional(of_type(six.text_type))],
        method=[optional(of_type(six.text_type))])
    def create(self,
               brand_alias,
               brand_type,
               profile_uuid,
               secondary_vetting=False,
               business_contact_email='',
               url='',
               method='POST'
        ):
        return self.client.request('POST', ('10dlc', 'Brand'),
                                   to_param_dict(self.create, locals()))


    @validate_args(brand_id=[required(of_type(six.text_type))])
    def get_usecases(self, brand_id):
        return self.client.request(
            'GET', ('10dlc','Brand', brand_id, 'usecases'), response_type=None)

    @validate_args(
        brand_id=[required(of_type(six.text_type))],
        business_contact_email=[optional(of_type(six.text_type))])
    def trigger_authplus(self, brand_id, business_contact_email=None):
        """
        Start Auth+ for a brand: the business contact email gets a PIN to verify.
        Without business_contact_email, the email on the brand's profile is used.

        Charged when accepted. If the call times out or returns a 500, check
        authplus_status with get() before calling again: Auth+ may have started.
        """
        data = {}
        if business_contact_email is not None:
            data['business_contact_email'] = business_contact_email
        return self.client.request(
            'POST', ('10dlc', 'Brand', brand_id, 'authplus'), data, response_type=None)

    @validate_args(brand_id=[required(of_type(six.text_type))])
    def resend_authplus(self, brand_id):
        """
        Resend the Auth+ PIN email while Auth+ is in progress. The previous PIN
        stops working. Free, and allowed an hour after the last PIN email.
        """
        return self.client.request(
            'POST', ('10dlc', 'Brand', brand_id, 'authplus', 'resend'), response_type=None)

    @validate_args(brand_id=[required(of_type(six.text_type))])
    def delete(self, brand_id):
        return self.client.request(
            'DELETE', ('10dlc','Brand', brand_id), response_type=None)

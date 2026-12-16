import json

from plivo import exceptions
from tests.base import PlivoResourceTestCase
from tests.decorators import with_response

class BrandTest(PlivoResourceTestCase):
    @with_response(200)
    def test_create(self):
        response = self.client.brand.create( 
                brand_alias = "brand name sample",
                brand_type="STARTER",
                profile_uuid="201faedc-7df9-4840-9ab1-3997ce3f7cf4",
                secondary_vetting=False,
                url="http://example.come/test",
                method="POST")
        self.assertEqual('POST', self.client.current_request.method)
        self.assertUrlEqual(
            'https://api.plivo.com/v1/Account/MAXXXXXXXXXXXXXXXXXX/10dlc/Brand/',
            self.client.current_request.url)

    @with_response(200)
    def test_get(self):
        response = self.client.brand.get(brand_id='BRPXS6E')
        self.client.set_expected_response(
            status_code=202, data_to_return=response)
        # Verifying the endpoint hit
        self.assertUrlEqual(
            'https://api.plivo.com/v1/Account/MAXXXXXXXXXXXXXXXXXX/10dlc/Brand/BRPXS6E/',
            self.client.current_request.url)

        # Verifying the method used
        self.assertEqual('GET', self.client.current_request.method)

    @with_response(200)
    def test_list(self):
        res = self.client.brand.list(limit=2, offset=0)
        # Test if ListResponseObject's __iter__ is working correctly
        self.assertGreater(len(list(res.brands)), 0)
        # Verifying the endpoint hit
        self.assertUrlEqual(
            'https://api.plivo.com/v1/Account/MAXXXXXXXXXXXXXXXXXX/10dlc/Brand/?limit=2&offset=0',
            self.client.current_request.url)
        # Verifying the method used
        self.assertEqual('GET', self.client.current_request.method)

    @with_response(200)
    def test_get_usecases(self):
        response = self.client.brand.get_usecases(brand_id='BRPXS6E')
        self.client.set_expected_response(
            status_code=202, data_to_return=response)
        # Verifying the endpoint hit
        self.assertUrlEqual(
            'https://api.plivo.com/v1/Account/MAXXXXXXXXXXXXXXXXXX/10dlc/Brand/BRPXS6E/usecases/',
            self.client.current_request.url)

        # Verifying the method used
        self.assertEqual('GET', self.client.current_request.method)

    @with_response(200)
    def test_delete(self):
        response = self.client.brand.delete(brand_id='BRPXS6E')
        self.client.set_expected_response(
            status_code=202, data_to_return=response)
        # Verifying the endpoint hit
        self.assertUrlEqual(
            'https://api.plivo.com/v1/Account/MAXXXXXXXXXXXXXXXXXX/10dlc/Brand/BRPXS6E/',
            self.client.current_request.url)
        
        # Verifying the method used
        self.assertEqual('DELETE', self.client.current_request.method)

    @with_response(200)
    def test_trigger_authplus(self):
        response = self.client.brand.trigger_authplus(
            'BRPXS6E', business_contact_email='jane.doe@example.com')
        self.assertEqual('INITIATED', response.authplus_status)
        self.assertEqual('POST', self.client.current_request.method)
        self.assertUrlEqual(
            'https://api.plivo.com/v1/Account/MAXXXXXXXXXXXXXXXXXX/10dlc/Brand/BRPXS6E/authplus/',
            self.client.current_request.url)
        self.assertEqual(
            {'business_contact_email': 'jane.doe@example.com'},
            json.loads(self.client.current_request.body))

    @with_response(200, method_name='trigger_authplus')
    def test_trigger_authplus_with_profile_email(self):
        self.client.brand.trigger_authplus('BRPXS6E')
        self.assertEqual({}, json.loads(self.client.current_request.body))

    @with_response(200)
    def test_resend_authplus(self):
        response = self.client.brand.resend_authplus('BRPXS6E')
        self.assertEqual('Verification email sent.', response.message)
        self.assertEqual('POST', self.client.current_request.method)
        self.assertUrlEqual(
            'https://api.plivo.com/v1/Account/MAXXXXXXXXXXXXXXXXXX/10dlc/Brand/BRPXS6E/authplus/resend/',
            self.client.current_request.url)

    @with_response(200, method_name='list')
    def test_list_filters_by_authplus_status(self):
        res = self.client.brand.list(authplus_status='REQUIRED,FAILED')
        self.assertUrlEqual(
            'https://api.plivo.com/v1/Account/MAXXXXXXXXXXXXXXXXXX/10dlc/Brand/?authplus_status=REQUIRED,FAILED',
            self.client.current_request.url)
        self.assertEqual('COMPLETED', res.brands[0]['authplus_status'])
        self.assertEqual('jane.doe@example.com', res.brands[0]['business_contact_email'])
        self.assertNotIn('authplus_status', res.brands[1])

    @with_response(200, method_name='get')
    def test_get_returns_authplus_fields(self):
        response = self.client.brand.get('BRPXS6E')
        self.assertEqual('COMPLETED', response.brand['authplus_status'])
        self.assertEqual('jane.doe@example.com', response.brand['business_contact_email'])

    def test_trigger_authplus_refused(self):
        self.client.set_expected_response(409, {
            'api_id': 'e1474046-0723-11ed-ab02-0242ac110004',
            'error': 'Auth+ is already completed for this brand.'})
        with self.assertRaises(exceptions.PlivoRestError) as refused:
            self.client.brand.trigger_authplus('BRPXS6E')
        self.assertIn('Auth+ is already completed for this brand.', str(refused.exception))

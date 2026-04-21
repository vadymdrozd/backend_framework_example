from dataclasses import dataclass
from dotenv import load_dotenv

load_dotenv()


@dataclass(init=False, frozen=True)
class SuperAdminEndpointsCollection:
    humany_logs: str = f"/super-admin/logs"
    features: str = f"/features-all"
    actyvnosti: str = f"/manager/activity-types"
    slovari_mova: str = f"/dictionary/language"
    relizy_bunkeru: str = f"/server-release"
    plany_pidpysok: str = f"/super-admin/tariff-plans"
    plany_pidpysok_features: str = f"/super-admin/tariff-functions"
    plany_pidpysok_zaklady: str = f"/super-admin/institution-tariff-plans"
    plany_pidpysok_nalashtuvannya: str = f"/super-admin/system-settings"
    support_predmety: str = f"/manager/subjects"
    support_kody: str = f"/1/institution-creation-codes"
    support_zzso: str = f"/manager/institutions/school"
    support_zzso_kartka_zakladu: str = f"/1/institution/"
    support_zzso_kartka_zakladu_all_tariff_plans: str = f"/institution/all-tariff-plans"
    support_upravlinnya_osvity: str = f"/manager/institutions/education-department"
    support_importy: str = f"/manager/imports"
    designer_predmety: str = f"/dictionary/subject"
    designer_gallery: str = f"/dictionary/gallery"
    integracii_klyuchi: str = f"/super-admin/integrations"
    integracii_aikom: str = f"/super-admin/integrations/institutions-aikoms"
